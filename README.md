# 1013R_R48_FIELD_LEDGER_RECOVERY_AND_PAGE_REBIND GPT Review

This is a small independent GPT review package. It does not publish the full `xiaobei-core` workspace.

## Review Conclusion

R48 keeps the current R21 / R25-R29 / R45-R47 page assets, but restores field authority to the historical canonical field ledger:

- Canonical field source: `1013I_R6N_R9A` 12 teacher-visible fields.
- Legacy governance source: `0956` 18 field scheme rows.
- Historical page render source: `1013I_R6O` render manifest.
- Current binding target: R21 page copy and R45-R47 existing edit-card bridge.

R45-R47 remains `PASS_AS_EDIT_CARD_BRIDGE_ONLY`; it is not a field standard.

## Required Review Files

- `artifacts/prep_room_recovered_field_ledger_1013R_R48.json`
- `artifacts/prep_room_current_page_field_diff_1013R_R48.json`
- `artifacts/prep_room_field_to_edit_card_bridge_1013R_R48.json`
- `artifacts/prep_room_field_to_tool_intent_bridge_1013R_R48.json`
- `artifacts/prep_room_field_rebind_decision_report_1013R_R48.md`
- `artifacts/validate_1013R_R48_field_ledger_rebind_result.json`
- `validators/validate_1013R_R48_field_ledger_rebind.py`
- `validators/generate_1013R_R48_field_ledger_rebind.py`

## Validation Result

`validate_1013R_R48_field_ledger_rebind.py` passes.

Summary:

- canonical fields: 12
- legacy fields: 18
- rendered: 5
- renamed / alias needs rebind: 6
- missing: `material_requests`
- orphan UI: 0

## Hard Boundaries

- `do_not_rollback_r21=true`
- `do_not_create_new_page=true`
- `do_not_modify_r36=true`
- `provider_model_call_allowed=false`
- `runtime_integration_allowed=false`
- `database_write_allowed=false`
- `feishu_write_allowed=false`
- `memory_write_allowed=false`
- `formal_apply_allowed=false`
- `preview_only=true`
- `r25_r29_registry_is_field_standard=false`
- `r45_r47_edit_card_bridge_is_field_standard=false`

## GPT Review Prompt

Please review whether R48 correctly restores field authority without rolling back the page:

1. Confirm the 12 `1013I_R6N_R9A` canonical teacher-visible fields are all present in the recovered ledger.
2. Confirm the 18 `0956` legacy fields are all mapped as alias / inner slot / governance source and none are silently dropped.
3. Confirm current R21 page edit items are classified as `rendered`, `renamed`, or `missing` without inventing new field standards.
4. Confirm R45-R47 remains an existing edit-card bridge only and requires `canonical_field_key` / `target_field_key` before any candidate preview.
5. Confirm `material_requests` is restored as a missing material prompt only, not a formal course package write.

## Source References

The `source_refs/` folder contains only the minimum sources needed for this review:

- R9A teacher field model
- R9A backend mapping
- R6O render manifest
- 0956F review workspace preview
- current R21 HTML page copy
- R45-R47 backend bridge source

The `audit_inputs/` folder preserves the two GPT review instructions that triggered R48.
