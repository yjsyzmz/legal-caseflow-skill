---
name: legal-caseflow
description: "面向中文律所场景的案件材料处理 Skill。当用户需要从法律 PDF 提取信息、清洗案件表格、生成合同或法律函件初稿、核验案件字段、生成案件台账、整理案卷材料或检测缺失材料时触发。该 Skill 用于边界清晰、可复核、可追溯的法律运营流程，不提供自主法律意见。"
---

# Legal CaseFlow

## 目的

使用本 Skill 处理律所案件材料中的重复性运营任务：从来源文件提取事实，清洗结构化案件数据，生成需律师复核的合同或函件初稿，跨文件核验字段，生成案件台账，并识别缺失材料。

本 Skill 服务于法律运营与材料处理，不提供法律咨询，不替代律师判断。

## 核心路线

处理前先选择一个标准路线：

- `pdf_extract`：从 PDF 提取文本、表格与目标字段。
- `contract_generate`：生成合同或法律函件的律师复核初稿。
- `table_clean`：清洗、规范化、去重并导出案件表格。
- `case_ledger`：将提取记录整理为案件管理台账。
- `field_verify`：跨文件比对字段并报告冲突。
- `document_packaging`：整理案卷材料并检测缺失项。

路线不明确或需要串联多个路线时，读取 `references/route_selection.md`。

## 为什么是 Skill 而不是 Agent

法律材料处理更需要稳定路线、证据锚定、清晰边界和人工复核，而不是开放式自主规划。完整产品判断见 `references/why-skill-not-agent.md`。

## 上下文加载规则

只加载当前路线需要的文件：

- 输入字段：`references/input_schema.md`
- 流程阶段：`references/workflow_phases.md`
- 路线清单：`references/checklist_*.md`
- 安全协议：`protocols/` 下相关文件
- 输出形态：`templates/` 与 `references/output_requirements.md`
- 脚本：按需运行 `scripts/` 中的提取、清洗、校验、台账和评测脚本。

## 硬性约束

- 不提供法律意见。
- 不把法律结论表述为确定结论。
- 不编造缺失事实、日期、金额、条款、主体或法律依据。
- 不进行立案、提交、发送、签署或任何外部状态变更。
- 不提交或暴露真实客户/案件数据。
- 保留原始文件，并明确标注不确定性。

## 输出协议

最终输出应包含：

- 使用的路线。
- 已处理文件。
- 结构化结果或生成初稿。
- 可获得时提供来源位置。
- 冲突、缺失字段和不确定项。
- 已生成交付物。
- 限制说明与人工复核要求。

默认使用 `templates/output_report_template.md`。

## 人工复核门

交付前必须执行 `protocols/manual_review_gate.md`。合同、函件、备忘录等生成文本必须标注为“初稿/需律师复核”。不确定或无依据内容标记为 `需人工复核`。
