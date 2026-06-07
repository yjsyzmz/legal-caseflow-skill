# 案件台账生成示例

## 输入 Stub

- 文件：`合成案件记录.json`
- 记录来源：PDF 提取结果和人工补充字段
- 输出：案件台账 CSV/XLSX

## 命令 / 提示词

```text
使用 legal-caseflow 的 case_ledger 路线，将合成案件记录.json 生成案件台账。缺少案号、负责人或下一步动作的记录请标记为 需人工复核。
```

## 期望输出

- `case_ledger.csv`
- `case_ledger.xlsx`
- 台账包含 `case_id`、`case_number`、`case_name`、`responsible_lawyer`、`review_required`、`source_files` 等字段。

## Skill 做了什么

Skill 将结构化记录映射到标准台账列，保留来源文件，并对缺失核心字段设置复核标记。

## 人工复核备注

台账可用于案件管理准备，但不得替代律师对案件阶段、下一步动作和责任分配的判断。
