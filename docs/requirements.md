# 需求文档

## 1. 问题定义
统计合成用户行为日志的每日活跃用户数（DAU）和每日事件量（PV），验证去重规则。

## 2. 用户与使用场景
用户：课程教师/验收人。
场景：运行程序，输入样例CSV，得到DAU/PV统计表和测试结果。

## 3. 输入
字段：
- event_id：事件唯一标识
- user_id：用户标识
- event_time：事件时间，格式 YYYY-MM-DD HH:MM:SS
- event_type：事件类型，允许 view/click/login/logout
- page_id：页面标识
- device_id：设备标识

## 4. 输出
- outputs/dau.csv：date, dau
- outputs/pv.csv：date, pv
- outputs/cleaned_events.csv：清洗后明细
- 控制台输出测试核对结果

## 5. 清洗规则
1. 无法解析 event_time 的记录丢弃
2. user_id 为空或非法的记录丢弃
3. event_id 重复只保留最早一条
4. event_type 不在允许集合内的记录丢弃

## 6. 统计规则
- DAU：按 date + user_id 去重计数
- PV：按 date 统计清洗后事件条数
- 同一用户同一天多条行为只计1个DAU
- 同一用户跨天分别计入不同日期

## 7. 验收条件与预期结果
小样例手工预期：
- 2026-10-12：DAU=2（u1,u2），PV=3
- 2026-10-13：DAU=3（u1,u2,u3），PV=3
程序输出必须一致。

## 8. 非目标
不做真实用户隐私数据采集；不做复杂推荐算法。