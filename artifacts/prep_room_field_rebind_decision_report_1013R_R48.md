# 1013R_R48_FIELD_LEDGER_RECOVERY_AND_PAGE_REBIND

## 结论

本轮不回退 R21 页面，不新增静态页，不接 provider/model/runtime。R45-R47 保留为既有编辑卡桥接，但字段权威恢复到 1013I_R6N_R9A 的 12 个教师可见字段；0956 的 18 个历史字段只作为 legacy alias / inner slot / governance source。

## Source Of Truth

- Canonical 字段：`1013I_R6N_R9A` 的 12 个教师可见字段。
- 历史治理：`0956` 的 18 个开放字段定义。
- 页面渲染映射：`1013I_R6O` 的 render manifest。
- 当前承载：`1013R_R21` 页面副本和 `R45-R47` 既有编辑卡桥接。

## 当前页面差异

- Canonical 字段数：12
- 0956 legacy 字段数：18
- 当前页面编辑项数：11
- rendered：5
- renamed / alias 待重接：6
- missing：1，清单：material_requests
- orphan_ui：0

## 字段台账

| field_key | 教师标签 | 页面状态 | 动作 | 当前编辑项 | legacy aliases |
| --- | --- | --- | --- | --- | --- |
| `unit_basic_info` | 单元信息 | renamed | rebind | unit_info | unit_info, unit_theme |
| `curriculum_basis` | 课标依据 | rendered | keep | curriculum_basis | None |
| `core_literacy_goals` | 核心素养 | renamed | rebind | core_literacy | core_literacy, big_idea, unit_learning_goal |
| `student_starting_point` | 学生起点 | renamed | rebind | student_start | student_start, student_context |
| `unit_questions` | 单元问题 | rendered | keep | unit_questions | big_idea, essential_question, guiding_question |
| `knowledge_and_skills` | 知识与技能 | renamed | rebind | knowledge_skills | knowledge_skills, unit_learning_goal |
| `performance_task` | 表现任务 | rendered | keep | performance_task | performance_task |
| `learning_progression` | 学习推进 | rendered | keep | learning_progression | learning_stage |
| `lesson_task_chain` | 课时任务链 | renamed | rebind | lesson_chain | lesson_chain, learning_task, guiding_question, learning_activity |
| `assessment_evidence` | 评价证据 | rendered | keep | assessment_evidence | task_assessment_points, learning_assessment, assessment_scaffold |
| `skills_materials_scaffolds` | 材料与支架 | renamed | rebind | materials_scaffolds | materials_and_scaffolds, materials_scaffolds, context_scaffold, task_scaffold, resource_scaffold, strategy_scaffold, learning_sheet, assessment_scaffold |
| `material_requests` | 资料补充 | missing | rebind | None | learning_sheet |

## 编辑卡桥接决策

- R45-R47 状态：`bridge_only_not_field_standard`。
- R45-R47 的候选必须增加 `canonical_field_key` / `target_field_key` / `explicit_alias_of` 后，才能被当前页面识别为字段候选。
- 候选只能落到已有“修改前 / 修改后 / 小教建议”编辑卡，不允许再在正文中落独立蓝卡。

## 工具意图桥接决策

- 工具入口数量：9
- 工具 registry 不是字段标准；每个工具意图必须先解析到 canonical field_key，再进入预览或编辑卡。
- `material_requests` 恢复为资料补充提示字段，只能提示补资料，不写入正式课包。

## 边界

- `do_not_rollback_r21=true`
- `do_not_create_new_page=true`
- `do_not_modify_r36=true`
- `provider_model_call_allowed=false`
- `runtime_integration_allowed=false`
- `formal_apply_allowed=false`
- `preview_only=true`
