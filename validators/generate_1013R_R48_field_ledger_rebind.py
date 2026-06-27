from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STAGE = "1013R_R48_FIELD_LEDGER_RECOVERY_AND_PAGE_REBIND"
OUT_DIR = ROOT / "outputs" / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1" / "1013R_R48_field_ledger_recovery_and_page_rebind"

R9A_FIELD_MODEL = ROOT / "outputs" / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1" / "1013I_R6N_R9A_field_label_disambiguation_before_runtime_schema" / "big_unit_teacher_visible_field_model_1013I_R6N_R9A.json"
R9A_BACKEND_MAPPING = ROOT / "outputs" / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1" / "1013I_R6N_R9A_field_label_disambiguation_before_runtime_schema" / "big_unit_backend_field_mapping_1013I_R6N_R9A.json"
R6O_RENDER_MANIFEST = ROOT / "outputs" / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1" / "1013I_R6O_big_unit_field_model_to_page_render_fixture" / "big_unit_field_render_manifest_1013I_R6O.json"
LEGACY_0956_PREVIEW = ROOT / "outputs" / "field_scheme_0956F" / "review_workspace_preview_0956F.json"
CURRENT_R21_HTML = ROOT / "outputs" / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1" / "1013R_R21_page_copy_binds_unified_package" / "prep_room_page_copy_binds_unified_package_1013R_R21.html"
R45_R47_BACKEND = ROOT / "backend" / "xiaobei_ai" / "prep_room_in_page_model_quality_loop_1013R_R45_R47.py"

ALLOWED_STATUS = [
    "rendered",
    "unbound",
    "missing",
    "renamed",
    "orphan_ui",
    "archive_candidate",
]
ALLOWED_ACTION = [
    "keep",
    "rebind",
    "alias",
    "split",
    "merge",
    "archive",
    "needs_teacher_review",
]

SHORT_PAGE_ALIASES = {
    "unit_basic_info": ["unit_info"],
    "core_literacy_goals": ["core_literacy"],
    "student_starting_point": ["student_start"],
    "knowledge_and_skills": ["knowledge_skills"],
    "lesson_task_chain": ["lesson_chain"],
    "skills_materials_scaffolds": ["materials_scaffolds", "materials_and_scaffolds"],
}

LEGACY_TO_CANONICAL = {
    "student_context": ["student_starting_point"],
    "unit_theme": ["unit_basic_info"],
    "big_idea": ["unit_questions", "core_literacy_goals"],
    "essential_question": ["unit_questions"],
    "unit_learning_goal": ["core_literacy_goals", "knowledge_and_skills"],
    "performance_task": ["performance_task"],
    "task_assessment_points": ["assessment_evidence"],
    "learning_stage": ["learning_progression"],
    "learning_task": ["lesson_task_chain"],
    "guiding_question": ["unit_questions", "lesson_task_chain"],
    "learning_activity": ["lesson_task_chain"],
    "learning_assessment": ["assessment_evidence"],
    "context_scaffold": ["skills_materials_scaffolds"],
    "task_scaffold": ["skills_materials_scaffolds"],
    "resource_scaffold": ["skills_materials_scaffolds"],
    "strategy_scaffold": ["skills_materials_scaffolds"],
    "learning_sheet": ["skills_materials_scaffolds", "material_requests"],
    "assessment_scaffold": ["assessment_evidence", "skills_materials_scaffolds"],
}

TOOL_INTENTS = [
    {
        "tool_id": "prep_notebook",
        "label": "备课本",
        "intent": "open_lesson_or_unit_prep_book",
        "canonical_field_keys": [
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
        ],
        "route_decision": "left_catalog_to_current_lesson_with_field_context",
    },
    {
        "tool_id": "big_unit",
        "label": "大单元",
        "intent": "open_big_unit_design_context",
        "canonical_field_keys": [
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
        ],
        "route_decision": "left_catalog_unit_scope_not_flow_relation",
    },
    {
        "tool_id": "courseware",
        "label": "课件",
        "intent": "generate_or_preview_courseware",
        "canonical_field_keys": [
            "lesson_task_chain",
            "learning_progression",
            "skills_materials_scaffolds",
            "material_requests",
        ],
        "route_decision": "right_panel_courseware_draft_and_preview",
    },
    {
        "tool_id": "display_screen",
        "label": "大屏",
        "intent": "generate_or_preview_classroom_display",
        "canonical_field_keys": [
            "lesson_task_chain",
            "learning_progression",
            "skills_materials_scaffolds",
            "material_requests",
        ],
        "route_decision": "right_panel_display_draft_and_preview",
    },
    {
        "tool_id": "learning_sheet",
        "label": "学习单",
        "intent": "generate_or_preview_learning_sheet",
        "canonical_field_keys": [
            "lesson_task_chain",
            "assessment_evidence",
            "skills_materials_scaffolds",
            "material_requests",
        ],
        "route_decision": "right_panel_derivative_draft",
    },
    {
        "tool_id": "evaluation_form",
        "label": "评价表",
        "intent": "generate_or_preview_assessment_form",
        "canonical_field_keys": [
            "assessment_evidence",
            "performance_task",
            "lesson_task_chain",
        ],
        "route_decision": "right_panel_evaluation_preview_required",
    },
    {
        "tool_id": "source_evidence",
        "label": "资料来源与依据",
        "intent": "inspect_source_and_missing_materials",
        "canonical_field_keys": [
            "curriculum_basis",
            "student_starting_point",
            "assessment_evidence",
            "skills_materials_scaffolds",
            "material_requests",
        ],
        "route_decision": "right_panel_source_and_material_request",
    },
    {
        "tool_id": "teacher_confirm",
        "label": "教师确认门",
        "intent": "confirm_before_formal_package_or_export",
        "canonical_field_keys": [
            "curriculum_basis",
            "student_starting_point",
            "assessment_evidence",
            "material_requests",
        ],
        "route_decision": "top_right_action_gate",
    },
    {
        "tool_id": "xiaojiao_entry",
        "label": "小教入口",
        "intent": "route_teacher_intent_to_field_candidate",
        "canonical_field_keys": [
            "lesson_task_chain",
            "learning_progression",
            "assessment_evidence",
            "skills_materials_scaffolds",
            "material_requests",
        ],
        "route_decision": "composer_to_existing_edit_card_not_blue_standalone_card",
    },
]


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: dict) -> None:
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def parse_r6p_edit_items(html_path: Path) -> list[dict]:
    text = html_path.read_text(encoding="utf-8")
    match = re.search(
        r'<script[^>]+id=["\']r6p-section-edit-data["\'][^>]*>(.*?)</script>',
        text,
        flags=re.S,
    )
    if not match:
        return []
    raw = match.group(1).strip()
    data = json.loads(raw)
    items = data if isinstance(data, list) else data.get("items", [])
    normalized = []
    for item in items:
        field_id = item.get("id") or item.get("field_key") or item.get("key")
        normalized.append(
            {
                "current_page_edit_id": field_id,
                "title": item.get("title") or item.get("label") or item.get("teacher_label"),
                "raw": item,
            }
        )
    return normalized


def list_or_empty(value) -> list:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def collect_backend_targets(field_key: str, backend_mapping: dict, model_field: dict) -> list[str]:
    direct = list_or_empty(model_field.get("backend_reuse_target"))
    for row in backend_mapping.get("field_mappings", []):
        if row.get("field_key") == field_key:
            mapped = (
                row.get("backend_targets")
                or row.get("backend_reuse_target")
                or row.get("reuse_targets")
                or row.get("targets")
            )
            return list(dict.fromkeys([*direct, *list_or_empty(mapped)]))
    return direct


def build_legacy_rows(legacy_preview: dict) -> list[dict]:
    rows = legacy_preview.get("viewmodel_payload", {}).get("field_rows", [])
    if not rows:
        rows = legacy_preview.get("schema_payload", {}).get("field_schemes", [{}])[0].get("fields", [])
    normalized = []
    for row in rows:
        key = row.get("field_key")
        if key:
            normalized.append(
                {
                    "legacy_field_key": key,
                    "label": row.get("label"),
                    "teacher_label": row.get("teacher_label"),
                    "field_purpose": row.get("field_purpose"),
                    "target_canonical_fields": LEGACY_TO_CANONICAL.get(key, []),
                    "mapping_role": "legacy_alias_or_inner_slot",
                }
            )
    return normalized


def page_binding_for(field_key: str, current_items: list[dict]) -> tuple[str | None, dict | None, str, str]:
    by_id = {item["current_page_edit_id"]: item for item in current_items}
    if field_key in by_id:
        return field_key, by_id[field_key], "rendered", "keep"
    for alias in SHORT_PAGE_ALIASES.get(field_key, []):
        if alias in by_id:
            return alias, by_id[alias], "renamed", "rebind"
    return None, None, "missing", "rebind" if field_key == "material_requests" else "needs_teacher_review"


def legacy_aliases_for(field_key: str, model_field: dict, legacy_rows: list[dict]) -> list[str]:
    aliases = []
    for alias in list_or_empty(model_field.get("field_key_alias")):
        if alias:
            aliases.append(alias)
    aliases.extend(SHORT_PAGE_ALIASES.get(field_key, []))
    for row in legacy_rows:
        if field_key in row["target_canonical_fields"]:
            aliases.append(row["legacy_field_key"])
    return list(dict.fromkeys(aliases))


def render_slot_for(field_key: str, field: dict, render_manifest: dict, edit_id: str | None, edit_item: dict | None) -> dict:
    rendered_labels = set(render_manifest.get("rendered_teacher_fields", []))
    main_fields = render_manifest.get("main_surface_fields", [])
    return {
        "r6o_rendered": field.get("teacher_label") in rendered_labels,
        "r6o_teacher_label": field.get("teacher_label"),
        "r6o_main_surface_candidate": field.get("field_key") in main_fields or field.get("teacher_label") in main_fields,
        "render_layer": field.get("render_layer"),
        "current_page_edit_id": edit_id,
        "current_page_title": edit_item.get("title") if edit_item else None,
        "page_source": str(CURRENT_R21_HTML.relative_to(ROOT)),
    }


def edit_card_binding_for(field_key: str, edit_id: str | None, edit_item: dict | None, status: str) -> dict:
    return {
        "current_edit_id": edit_id,
        "current_edit_title": edit_item.get("title") if edit_item else None,
        "binding_status": status,
        "requires_canonical_field_key": status != "rendered",
        "required_patch": None
        if status == "rendered"
        else {
            "canonical_field_key": field_key,
            "explicit_alias_of": field_key if edit_id else None,
            "current_alias": edit_id,
        },
        "existing_edit_card_bridge": {
            "stage": "1013R_R45_R47",
            "status": "PASS_AS_EDIT_CARD_BRIDGE_ONLY",
            "not_field_standard": True,
        },
    }


def tool_intent_binding_for(field_key: str) -> dict:
    related = [
        {
            "tool_id": tool["tool_id"],
            "label": tool["label"],
            "intent": tool["intent"],
            "route_decision": tool["route_decision"],
        }
        for tool in TOOL_INTENTS
        if field_key in tool["canonical_field_keys"]
    ]
    return {
        "bindings": related,
        "formal_apply_allowed": False,
        "provider_model_call_allowed": False,
        "preview_only": True,
    }


def build_outputs() -> dict[str, dict]:
    field_model = load_json(R9A_FIELD_MODEL)
    backend_mapping = load_json(R9A_BACKEND_MAPPING)
    render_manifest = load_json(R6O_RENDER_MANIFEST)
    legacy_preview = load_json(LEGACY_0956_PREVIEW)
    current_items = parse_r6p_edit_items(CURRENT_R21_HTML)
    legacy_rows = build_legacy_rows(legacy_preview)

    canonical_keys = [field["field_key"] for field in field_model.get("fields", [])]
    edit_ids = {item["current_page_edit_id"] for item in current_items}
    canonical_or_alias_ids = set(canonical_keys)
    for aliases in SHORT_PAGE_ALIASES.values():
        canonical_or_alias_ids.update(aliases)

    ledger_rows = []
    current_page_items = []
    renamed_or_alias = []
    missing = []
    rendered = []
    for field in field_model.get("fields", []):
        field_key = field["field_key"]
        edit_id, edit_item, status, action = page_binding_for(field_key, current_items)
        if status == "rendered":
            rendered.append(field_key)
        elif status == "renamed":
            renamed_or_alias.append(
                {
                    "field_key": field_key,
                    "current_page_edit_id": edit_id,
                    "canonical_label": field.get("teacher_label"),
                    "action": "rebind",
                }
            )
        elif status == "missing":
            missing.append(field_key)

        backend_targets = collect_backend_targets(field_key, backend_mapping, field)
        single_lesson_targets = list_or_empty(field.get("single_lesson_inheritance_target"))
        row = {
            "field_key": field_key,
            "canonical_label": field.get("teacher_label"),
            "legacy_aliases": legacy_aliases_for(field_key, field, legacy_rows),
            "source_stage": "1013I_R6N_R9A",
            "governance_source": {
                "stage": "0956",
                "legacy_field_keys": [
                    legacy["legacy_field_key"]
                    for legacy in legacy_rows
                    if field_key in legacy["target_canonical_fields"]
                ],
                "policy_role": "legacy_alias_governance_source_not_page_standard",
            },
            "source_candidates": list_or_empty(field.get("source_candidates")),
            "backend_targets": backend_targets,
            "single_lesson_inheritance_targets": single_lesson_targets,
            "render_slot": render_slot_for(field_key, field, render_manifest, edit_id, edit_item),
            "edit_card_binding": edit_card_binding_for(field_key, edit_id, edit_item, status),
            "tool_intent_binding": tool_intent_binding_for(field_key),
            "current_page_status": status,
            "action": action,
        }
        ledger_rows.append(row)
        current_page_items.append(
            {
                "current_page_edit_id": edit_id,
                "canonical_field_key": field_key,
                "canonical_label": field.get("teacher_label"),
                "current_page_status": status,
                "action": action,
                "explicit_alias_of": field_key if edit_id and edit_id != field_key else None,
            }
        )

    orphan_ui = [
        {
            "current_page_edit_id": item["current_page_edit_id"],
            "title": item["title"],
            "current_page_status": "orphan_ui",
            "action": "needs_teacher_review",
        }
        for item in current_items
        if item["current_page_edit_id"] not in canonical_or_alias_ids
    ]

    legacy_unmapped = [
        legacy["legacy_field_key"]
        for legacy in legacy_rows
        if not legacy["target_canonical_fields"]
    ]

    boundary_flags = {
        "do_not_rollback_r21": True,
        "do_not_create_new_page": True,
        "do_not_modify_r36": True,
        "provider_model_call_allowed": False,
        "runtime_integration_allowed": False,
        "database_write_allowed": False,
        "feishu_write_allowed": False,
        "memory_write_allowed": False,
        "formal_apply_allowed": False,
        "preview_only": True,
        "r25_r29_registry_is_field_standard": False,
        "r45_r47_edit_card_bridge_is_field_standard": False,
    }

    ledger = {
        "stage": STAGE,
        "status": "field_authority_recovered_for_review",
        "source_priority": [
            {
                "rank": 1,
                "source": str(R9A_FIELD_MODEL.relative_to(ROOT)),
                "role": "canonical_teacher_visible_field_source",
            },
            {
                "rank": 2,
                "source": str(R9A_BACKEND_MAPPING.relative_to(ROOT)),
                "role": "canonical_backend_reuse_mapping",
            },
            {
                "rank": 3,
                "source": str(R6O_RENDER_MANIFEST.relative_to(ROOT)),
                "role": "historical_page_render_mapping",
            },
            {
                "rank": 4,
                "source": str(LEGACY_0956_PREVIEW.relative_to(ROOT)),
                "role": "legacy_field_governance_and_alias_source",
            },
            {
                "rank": 5,
                "source": str(CURRENT_R21_HTML.relative_to(ROOT)),
                "role": "current_page_and_edit_binding_target",
            },
        ],
        "boundary_flags": boundary_flags,
        "canonical_field_count": len(ledger_rows),
        "legacy_field_count": len(legacy_rows),
        "fields": ledger_rows,
        "legacy_field_mapping": legacy_rows,
    }

    diff = {
        "stage": STAGE,
        "boundary_flags": boundary_flags,
        "current_page_source": str(CURRENT_R21_HTML.relative_to(ROOT)),
        "current_page_edit_item_count": len(current_items),
        "canonical_field_count": len(ledger_rows),
        "summary": {
            "rendered": rendered,
            "renamed": [item["field_key"] for item in renamed_or_alias],
            "missing": missing,
            "orphan_ui": [item["current_page_edit_id"] for item in orphan_ui],
            "legacy_unmapped": legacy_unmapped,
        },
        "current_page_items": current_page_items,
        "renamed_or_alias_bindings": renamed_or_alias,
        "missing_canonical_fields": missing,
        "orphan_ui": orphan_ui,
        "decision": "keep_current_page_rebind_field_authority",
    }

    edit_bridge = {
        "stage": STAGE,
        "boundary_flags": boundary_flags,
        "current_page_source": str(CURRENT_R21_HTML.relative_to(ROOT)),
        "r45_r47_source": str(R45_R47_BACKEND.relative_to(ROOT)),
        "r45_r47_patch_candidate_policy": {
            "status": "bridge_only_not_field_standard",
            "requires_canonical_field_key": True,
            "required_candidate_fields": [
                "canonical_field_key",
                "target_field_key",
                "explicit_alias_of",
                "target_section",
                "target_step_id",
                "target_field",
            ],
            "allowed_destination": "existing_edit_card_before_after_suggestion_panel",
            "forbidden_destination": "new_standalone_blue_generation_card_on_page_body",
            "formal_apply_allowed": False,
        },
        "bindings": [
            {
                "field_key": row["field_key"],
                "canonical_label": row["canonical_label"],
                "current_page_edit_id": row["edit_card_binding"]["current_edit_id"],
                "current_page_status": row["current_page_status"],
                "action": row["action"],
                "required_patch": row["edit_card_binding"]["required_patch"],
            }
            for row in ledger_rows
        ],
        "field_patch_candidate_targeting_examples": [
            {
                "r45_r47_target_section": "teaching_process",
                "canonical_field_key": "lesson_task_chain",
                "target_field_key": "lesson_task_chain",
                "reason": "single lesson process patches must land inside the lesson task chain / teaching process field context",
            },
            {
                "r45_r47_target_field": "teacher_action",
                "canonical_field_key": "learning_progression",
                "target_field_key": "learning_progression",
                "reason": "teacher action wording is a step-level refinement under learning progression",
            },
            {
                "r45_r47_target_field": "assessment_or_evidence",
                "canonical_field_key": "assessment_evidence",
                "target_field_key": "assessment_evidence",
                "reason": "evaluation candidates must bind to assessment evidence before preview or export",
            },
        ],
    }

    tool_bridge = {
        "stage": STAGE,
        "boundary_flags": boundary_flags,
        "policy": {
            "tool_registry_is_not_field_standard": True,
            "tool_intent_must_resolve_to_canonical_field_key_before_candidate_preview": True,
            "preview_only": True,
            "formal_apply_allowed": False,
        },
        "tools": TOOL_INTENTS,
        "field_to_tool_index": {
            field_key: [
                {
                    "tool_id": tool["tool_id"],
                    "label": tool["label"],
                    "intent": tool["intent"],
                    "route_decision": tool["route_decision"],
                }
                for tool in TOOL_INTENTS
                if field_key in tool["canonical_field_keys"]
            ]
            for field_key in canonical_keys
        },
    }

    return {
        "prep_room_recovered_field_ledger_1013R_R48.json": ledger,
        "prep_room_current_page_field_diff_1013R_R48.json": diff,
        "prep_room_field_to_edit_card_bridge_1013R_R48.json": edit_bridge,
        "prep_room_field_to_tool_intent_bridge_1013R_R48.json": tool_bridge,
    }


def build_report(outputs: dict[str, dict]) -> str:
    ledger = outputs["prep_room_recovered_field_ledger_1013R_R48.json"]
    diff = outputs["prep_room_current_page_field_diff_1013R_R48.json"]
    edit_bridge = outputs["prep_room_field_to_edit_card_bridge_1013R_R48.json"]
    tool_bridge = outputs["prep_room_field_to_tool_intent_bridge_1013R_R48.json"]
    rows = ledger["fields"]
    status_counts = {status: 0 for status in ALLOWED_STATUS}
    for row in rows:
        status_counts[row["current_page_status"]] += 1

    field_lines = []
    for row in rows:
        field_lines.append(
            f"| `{row['field_key']}` | {row['canonical_label']} | "
            f"{row['current_page_status']} | {row['action']} | "
            f"{row['render_slot']['current_page_edit_id'] or 'None'} | "
            f"{', '.join(row['legacy_aliases']) or 'None'} |"
        )

    return "\n".join(
        [
            f"# {STAGE}",
            "",
            "## 结论",
            "",
            "本轮不回退 R21 页面，不新增静态页，不接 provider/model/runtime。R45-R47 保留为既有编辑卡桥接，但字段权威恢复到 1013I_R6N_R9A 的 12 个教师可见字段；0956 的 18 个历史字段只作为 legacy alias / inner slot / governance source。",
            "",
            "## Source Of Truth",
            "",
            "- Canonical 字段：`1013I_R6N_R9A` 的 12 个教师可见字段。",
            "- 历史治理：`0956` 的 18 个开放字段定义。",
            "- 页面渲染映射：`1013I_R6O` 的 render manifest。",
            "- 当前承载：`1013R_R21` 页面副本和 `R45-R47` 既有编辑卡桥接。",
            "",
            "## 当前页面差异",
            "",
            f"- Canonical 字段数：{ledger['canonical_field_count']}",
            f"- 0956 legacy 字段数：{ledger['legacy_field_count']}",
            f"- 当前页面编辑项数：{diff['current_page_edit_item_count']}",
            f"- rendered：{status_counts['rendered']}",
            f"- renamed / alias 待重接：{status_counts['renamed']}",
            f"- missing：{status_counts['missing']}，清单：{', '.join(diff['missing_canonical_fields']) or 'None'}",
            f"- orphan_ui：{len(diff['orphan_ui'])}",
            "",
            "## 字段台账",
            "",
            "| field_key | 教师标签 | 页面状态 | 动作 | 当前编辑项 | legacy aliases |",
            "| --- | --- | --- | --- | --- | --- |",
            *field_lines,
            "",
            "## 编辑卡桥接决策",
            "",
            f"- R45-R47 状态：`{edit_bridge['r45_r47_patch_candidate_policy']['status']}`。",
            "- R45-R47 的候选必须增加 `canonical_field_key` / `target_field_key` / `explicit_alias_of` 后，才能被当前页面识别为字段候选。",
            "- 候选只能落到已有“修改前 / 修改后 / 小教建议”编辑卡，不允许再在正文中落独立蓝卡。",
            "",
            "## 工具意图桥接决策",
            "",
            f"- 工具入口数量：{len(tool_bridge['tools'])}",
            "- 工具 registry 不是字段标准；每个工具意图必须先解析到 canonical field_key，再进入预览或编辑卡。",
            "- `material_requests` 恢复为资料补充提示字段，只能提示补资料，不写入正式课包。",
            "",
            "## 边界",
            "",
            "- `do_not_rollback_r21=true`",
            "- `do_not_create_new_page=true`",
            "- `do_not_modify_r36=true`",
            "- `provider_model_call_allowed=false`",
            "- `runtime_integration_allowed=false`",
            "- `formal_apply_allowed=false`",
            "- `preview_only=true`",
            "",
        ]
    )


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    outputs = build_outputs()
    for filename, payload in outputs.items():
        write_json(OUT_DIR / filename, payload)
    report = build_report(outputs)
    (OUT_DIR / "prep_room_field_rebind_decision_report_1013R_R48.md").write_text(report, encoding="utf-8", newline="\n")
    print(f"Wrote {len(outputs) + 1} R48 artifacts to {OUT_DIR}")


if __name__ == "__main__":
    main()
