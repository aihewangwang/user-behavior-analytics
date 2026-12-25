# 详细设计文档

## 1. 输入数据结构

### 1.1 CSV 字段
| 字段 | 类型 | 是否必填 | 说明 |
|---|---|---|---|
| event_id | string | 是 | 事件唯一标识，用于去重 |
| user_id | string | 是 | 用户标识，为空视为无效 |
| event_time | string | 是 | 格式 `YYYY-MM-DD HH:MM:SS` |
| event_type | string | 是 | 仅允许 `view/click/login/logout` |
| page_id | string | 否 | 页面标识 |
| device_id | string | 否 | 设备标识 |

### 1.2 样例文件
`data/sample_events.csv`，共 10 条数据，覆盖：
- 同一用户同一天多条事件
- 同一用户跨天事件
- 重复 `event_id`
- 空 `user_id`
- 非法 `event_time`
- 未知 `event_type`

## 2. 输出数据结构

### 2.1 `outputs/dau.csv`
| 字段 | 类型 | 说明 |
|---|---|---|
| date | string | 日期 `YYYY-MM-DD` |
| dau | int | 当日去重活跃用户数 |

排序规则：按 `date` 升序。

### 2.2 `outputs/pv.csv`
| 字段 | 类型 | 说明 |
|---|---|---|
| date | string | 日期 |
| pv | int | 当日清洗后事件条数 |

排序规则：按 `date` 升序。

### 2.3 `outputs/cleaned_events.csv`
保留清洗后字段，附加 `date` 列，便于核对。

### 2.4 控制台输出
输出统计摘要：
- 原始行数
- 清洗后行数
- 各原因丢弃数
- DAU/PV 明细
- 与预期结果比对状态

## 3. 处理流程与函数设计

### 3.1 模块 `src/clean.py`
| 函数 | 输入 | 输出 | 职责 |
|---|---|---|---|
| `parse_time(s)` | 字符串 | datetime 或 None | 按 `%Y-%m-%d %H:%M:%S` 解析 |
| `is_valid_row(row)` | dict | bool | 校验 user_id、时间、事件类型 |
| `clean_events(rows)` | list[dict] | (cleaned, stats) | 过滤 + event_id 去重，返回清洗明细与丢弃统计 |

去重规则：
- 使用 `seen_event_ids = set()`
- 按输入顺序处理，首次出现保留，后续相同 `event_id` 丢弃
- 记录 `dup_event_id` 数量

过滤顺序建议：
1. 空 `event_id` 或空 `user_id`
2. 时间解析失败
3. `event_type` 不在白名单
4. `event_id` 重复

### 3.2 模块 `src/analyze.py`
| 函数 | 输入 | 输出 | 职责 |
|---|---|---|---|
| `compute_dau(cleaned)` | list[dict] | dict[date, int] | 按 `date + user_id` 去重计数 |
| `compute_pv(cleaned)` | list[dict] | dict[date, int] | 按 `date` 统计条数 |
| `write_csv(path, header, rows)` | 路径/表头/行 | None | 写 CSV |
| `main()` | 无 | None | 串联读取、清洗、统计、输出 |

DAU 实现：
- `date_users = defaultdict(set)`
- 对每条记录 `date_users[row["date"]].add(row["user_id"])`
- DAU = 每个日期集合长度

PV 实现：
- `date_counts = Counter(row["date"] for row in cleaned)`

### 3.3 模块 `src/visualize.py`
| 函数 | 输入 | 输出 | 职责 |
|---|---|---|---|
| `plot_dau(dau_dict, out_path)` | DAU 字典/图片路径 | None | 绘制 DAU 趋势图 |

若 matplotlib 不可用，则跳过绘图并在控制台提示，不影响核心统计。

### 3.4 模块 `src/generate_data.py`
| 函数 | 输入 | 输出 | 职责 |
|---|---|---|---|
| `generate(n, out_path)` | 条数/路径 | None | 生成合成日志，用于性能测试 |

## 4. 测试设计

### 4.1 小样例预期
输入 `data/sample_events.csv` 后：

| 日期 | DAU | PV | 活跃用户 |
|---|---|---|---|
| 2026-10-12 | 2 | 3 | u1, u2 |
| 2026-10-13 | 3 | 3 | u1, u2, u3 |

清洗统计预期：
- 原始 10 条
- 重复 event_id 丢弃 1 条（e7）
- 空 user_id 丢弃 1 条（e8）
- 非法时间丢弃 1 条（e9）
- 未知事件类型丢弃 1 条（e10）
- 清洗后保留 6 条

### 4.2 测试用例
`tests/test_dau.py` 覆盖：
1. 同一用户同一天多条事件只计 1 个 DAU；
2. 同一用户跨天分别计入两天；
3. 重复 event_id 只保留一条；
4. 空 user_id 被过滤；
5. 非法时间被过滤；
6. 未知事件类型被过滤；
7. 小样例整体输出与预期 DAU/PV 一致。

## 5. 异常与边界处理
- 文件不存在：提示错误并退出；
- 缺少表头字段：报错并说明缺少字段；
- 空文件或仅表头：输出空统计，不崩溃；
- 同一 event_id 但内容不同：按首次出现保留；
- 时间字符串前后空格：strip 后解析。

## 6. 运行方式
```bash
python src/analyze.py --input data/sample_events.csv --outdir outputs
python -m pytest tests/test_dau.py