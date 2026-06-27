from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STAGE = "1013R_R48_FIELD_LEDGER_RECOVERY_AND_PAGE_REBIND"
PACKAGE_ARTIFACTS = ROOT / "artifacts"
REPO_ARTIFACTS = ROOT / "outputs" / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1" / "1013R_R48_field_ledger_recovery_and_page_rebind"
OUT_DIR = PACKAGE_ARTIFACTS if PACKAGE_ARTIFACTS.exists() else REPO_ARTIFACTS

LEDGER = OUT_DIR / "prep_room_recovered_field_ledger_1013R_R48.json"
DIFF = OUT_DIR / "prep_room_current_page_field_diff_1013R_R48.json"
EDIT_BRIDGE = OUT_DIR / "prep_room_field_to_edit_card_bridge_1013R_R48.json"
TOOL_BRIDGE = OUT_DIR / "prep_room_field_to_tool_intent_bridge_1013R_R48.json"
REPORT = OUT_DIR / "prep_room_field_rebind_decision_report_1013R_R48.md"
RESULT = OUT_DIR / "validate_1013R_R48_field_ledger_rebind_result.json"

CANONICAL_FIELDS = [
    "unit_basic_info",
    "curriculum_basis",
    "core_literacy_goals",
    "student_starting_point",
    "unit_questions",
    "knowledge_and_skills",
    "performance_task",
    "learning_progression",
    "lesson_task_chain",
    "assessment_evidence",
    "skills_materials_scaffolds",
    "material_requests",
]

LEGACY_0956_FIELDS = [
    "student_context",
    "unit_theme",
    "big_idea",
    "essential_question",
    "unit_learning_goal",
    "performance_task",
    "task_assessment_points",
    "learning_stage",
    "learning_task",
    "guiding_question",
    "learning_activity",
    "learning_assessment",
    "context_scaffold",
    "task_scaffold",
    "resource_scaffold",
    "strategy_scaffold",
    "learning_sheet",
    "assessment_scaffold",
]

REQUIRED_ROW_KEYS = [
    "field_key",
    "canonical_label",
    "legacy_aliases",
    "source_stage",
    "governance_source",
    "source_candidates",
    "backend_targets",
    "single_lesson_inheritance_targets",
    "render_slot",
    "edit_card_binding",
    "tool_intent_binding",
    "current_page_status",
    "action",
]

ALLOWED_STATUS = {
    "rendered",
    "unbound",
    "missing",
    "renamed",
    "orphan_ui",
    "archive_candidate",
}

ALLOWED_ACTION = {
    "keep",
    "rebind",
    "alias",
    "split",
    "merge",
    "archive",
    "needs_teacher_review",
}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def add_error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def validate_boundary_flags(payload: dict, errors: list[str], label: str) -> None:
    flags = payload.get("boundary_flags", {})
    expected_false = [
        "provider_model_call_allowed",
        "runtime_integration_allowed",
        "database_write_allowed",
        "feishu_write_allowed",
        "memory_write_allowed",
        "formal_apply_allowed",
        "r25_r29_registry_is_field_standard",
        "r45_r47_edit_card_bridge_is_field_standard",
    ]
    expected_true = [
        "do_not_rollback_r21",
        "do_not_create_new_page",
        "do_not_modify_r36",
        "preview_only",
    ]
    for key in expected_false:
        add_error(errors, flags.get(key) is False, f"{label}: boundary flag {key} must be false")
    for key in expected_true:
        add_error(errors, flags.get(key) is True, f"{label}: boundary flag {key} must be true")


def main() -> int:
    errors: list[str] = []
    required_files = [LEDGER, DIFF, EDIT_BRIDGE, TOOL_BRIDGE, REPORT]
    for path in required_files:
        add_error(errors, path.exists(), f"missing required artifact: {path.relative_to(ROOT)}")
    if errors:
        write_result(errors, {}, {})
        return 1

    ledger = load_json(LEDGER)
    diff = load_json(DIFF)
    edit_bridge = load_json(EDIT_BRIDGE)
    tool_bridge = load_json(TOOL_BRIDGE)
    report_text = REPORT.read_text(encoding="utf-8")

    validate_boundary_flags(ledger, errors, "ledger")
    validate_boundary_flags(diff, errors, "diff")
    validate_boundary_flags(edit_bridge, errors, "edit_bridge")
    validate_boundary_flags(tool_bridge, errors, "tool_bridge")

    rows = ledger.get("fields", [])
    row_by_key = {row.get("field_key"): row for row in rows}
    add_error(errors, ledger.get("stage") == STAGE, "ledger stage mismatch")
    add_error(errors, len(rows) == 12, "ledger must contain exactly 12 canonical rows")
    add_error(errors, set(row_by_key) == set(CANONICAL_FIELDS), "ledger canonical field set mismatch")

    legacy_rows = ledger.get("legacy_field_mapping", [])
    legacy_keys = {row.get("legacy_field_key") for row in legacy_rows}
    add_error(errors, len(legacy_rows) == 18, "legacy field mapping must contain exactly 18 rows")
    add_error(errors, set(LEGACY_0956_FIELDS).issubset(legacy_keys), "not all 0956 legacy fields are mapped")
    for legacy in legacy_rows:
        targets = legacy.get("target_canonical_fields", [])
        add_error(errors, bool(targets), f"legacy field {legacy.get('legacy_field_key')} has no canonical target")
        for target in targets:
            add_error(errors, target in CANONICAL_FIELDS, f"legacy field {legacy.get('legacy_field_key')} maps to unknown canonical field {target}")

    for row in rows:
        key = row.get("field_key")
        for required_key in REQUIRED_ROW_KEYS:
            add_error(errors, required_key in row, f"{key}: missing required row key {required_key}")
        add_error(errors, row.get("source_stage") == "1013I_R6N_R9A", f"{key}: source_stage must be 1013I_R6N_R9A")
        add_error(errors, row.get("current_page_status") in ALLOWED_STATUS, f"{key}: invalid current_page_status")
        add_error(errors, row.get("action") in ALLOWED_ACTION, f"{key}: invalid action")
        add_error(errors, isinstance(row.get("legacy_aliases"), list), f"{key}: legacy_aliases must be a list")
        add_error(errors, isinstance(row.get("source_candidates"), list), f"{key}: source_candidates must be a list")
        add_error(errors, isinstance(row.get("backend_targets"), list), f"{key}: backend_targets must be a list")
        add_error(errors, isinstance(row.get("single_lesson_inheritance_targets"), list), f"{key}: single_lesson_inheritance_targets must be a list")
        add_error(errors, isinstance(row.get("render_slot"), dict), f"{key}: render_slot must be an object")
        add_error(errors, isinstance(row.get("edit_card_binding"), dict), f"{key}: edit_card_binding must be an object")
        add_error(errors, isinstance(row.get("tool_intent_binding"), dict), f"{key}: tool_intent_binding must be an object")

    material_requests = row_by_key.get("material_requests", {})
    add_error(errors, material_requests.get("current_page_status") == "missing", "material_requests must be marked missing in current page")
    add_error(errors, material_requests.get("action") in {"rebind", "needs_teacher_review"}, "material_requests action must request review or rebind")

    diff_items = diff.get("current_page_items", [])
    add_error(errors, len(diff_items) == 12, "diff must list all 12 canonical page items")
    for item in diff_items:
        key = item.get("canonical_field_key")
        add_error(errors, key in CANONICAL_FIELDS, f"diff item has unknown canonical field {key}")
        add_error(errors, item.get("current_page_status") in ALLOWED_STATUS, f"{key}: diff item has invalid status")
        add_error(errors, item.get("action") in ALLOWED_ACTION, f"{key}: diff item has invalid action")
    for orphan in diff.get("orphan_ui", []):
        add_error(errors, orphan.get("current_page_status") == "orphan_ui", "orphan UI rows must use orphan_ui status")
        add_error(errors, orphan.get("action") == "needs_teacher_review", "orphan UI rows must require teacher review")

    policy = edit_bridge.get("r45_r47_patch_candidate_policy", {})
    add_error(errors, policy.get("status") == "bridge_only_not_field_standard", "R45-R47 must remain bridge only")
    add_error(errors, policy.get("requires_canonical_field_key") is True, "R45-R47 bridge must require canonical_field_key")
    add_error(errors, policy.get("formal_apply_allowed") is False, "R45-R47 bridge must forbid formal apply")
    required_candidate_fields = set(policy.get("required_candidate_fields", []))
    add_error(
        errors,
        {"canonical_field_key", "target_field_key", "explicit_alias_of"}.issubset(required_candidate_fields),
        "R45-R47 bridge must require canonical field targeting fields",
    )
    add_error(errors, len(edit_bridge.get("bindings", [])) == 12, "edit bridge must list 12 canonical bindings")

    tool_policy = tool_bridge.get("policy", {})
    add_error(errors, tool_policy.get("tool_registry_is_not_field_standard") is True, "tool bridge must say tool registry is not field standard")
    add_error(errors, tool_policy.get("tool_intent_must_resolve_to_canonical_field_key_before_candidate_preview") is True, "tool intents must resolve to canonical field keys")
    field_to_tool = tool_bridge.get("field_to_tool_index", {})
    add_error(errors, set(CANONICAL_FIELDS).issubset(field_to_tool), "tool bridge must index all canonical fields")

    report_required_phrases = [
        "不回退 R21",
        "R45-R47",
        "1013I_R6N_R9A",
        "0956",
        "material_requests",
        "provider_model_call_allowed=false",
        "formal_apply_allowed=false",
    ]
    for phrase in report_required_phrases:
        add_error(errors, phrase in report_text, f"report missing required phrase: {phrase}")

    status_counts: dict[str, int] = {}
    for row in rows:
        status_counts[row["current_page_status"]] = status_counts.get(row["current_page_status"], 0) + 1
    summary = {
        "canonical_field_count": len(rows),
        "legacy_field_count": len(legacy_rows),
        "status_counts": status_counts,
        "missing": diff.get("missing_canonical_fields", []),
        "orphan_ui": [item.get("current_page_edit_id") for item in diff.get("orphan_ui", [])],
        "result_file": str(RESULT.relative_to(ROOT)),
    }

    write_result(errors, summary, {
        "ledger": str(LEDGER.relative_to(ROOT)),
        "diff": str(DIFF.relative_to(ROOT)),
        "edit_bridge": str(EDIT_BRIDGE.relative_to(ROOT)),
        "tool_bridge": str(TOOL_BRIDGE.relative_to(ROOT)),
        "report": str(REPORT.relative_to(ROOT)),
    })
    if errors:
        print("1013R_R48 validation: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print("1013R_R48 validation: PASS")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


def write_result(errors: list[str], summary: dict, artifacts: dict) -> None:
    RESULT.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "stage": STAGE,
        "status": "PASS" if not errors else "FAIL",
        "errors": errors,
        "summary": summary,
        "artifacts": artifacts,
    }
    RESULT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    raise SystemExit(main())
