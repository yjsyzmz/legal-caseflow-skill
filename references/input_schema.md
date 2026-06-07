# 输入结构

用于任务 intake。未知值写作 `missing`，不要猜测。

## 全局字段

```yaml
task_goal: 任务目标
file_type: 文件类型
document_count: 文档数量
jurisdiction_or_region: 管辖地/地区
client_position: 客户立场
case_stage: 案件阶段
output_preference: 输出偏好
confidentiality_level: 保密等级
```

## 路线专属字段

### `pdf_extract`

```yaml
document_type: 文档类型
ocr_needed: 是否需要 OCR
target_fields: 目标字段
```

### `contract_generate`

```yaml
contract_type: 合同/函件类型
party_info: 主体信息
key_terms: 关键条款
risk_preferences: 风险偏好
must_include_clauses: 必须包含条款
```

### `table_clean`

```yaml
input_table_type: 输入表格类型
required_columns: 必需列
dedupe_rules: 去重规则
normalization_rules: 规范化规则
```

### `case_ledger`

```yaml
case_fields: 案件字段
date_fields: 日期字段
status_fields: 状态字段
owner_fields: 负责人字段
```

### `field_verify`

```yaml
source_documents: 来源文档
fields_to_compare: 待比对字段
conflict_policy: 冲突处理规则
```

### `document_packaging`

```yaml
file_naming_rule: 文件命名规则
folder_structure: 目录结构
required_materials: 必需材料
version_priority: 版本优先级
```
