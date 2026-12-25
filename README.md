# 基于大数据的用户行为分析系统

## 1. 题目
题号03：基于大数据的用户行为分析系统——按日活跃用户统计与去重规则验证

## 2. 用户与目标
用户：课程教师/项目验收人。
目标：对合成用户行为日志进行清洗、去重，按日统计 DAU 和 PV，并用小样例核对去重规则。

## 3. 目录结构
```text
user-behavior-analytics/
├─ README.md
├─ requirements.txt
├─ .gitignore
├─ docs/
│  ├─ requirements.md
│  ├─ design-overall.md
│  ├─ design-detailed.md
│  └─ test-record.md
├─ data/
│  └─ sample_events.csv
├─ src/
│  ├─ clean.py
│  ├─ analyze.py
│  ├─ visualize.py
│  └─ generate_data.py
├─ tests/
│  └─ test_dau.py
├─ outputs/
└─ ai-records/
   ├─ ai-decision-01.md
   └─ ai-decision-02.md