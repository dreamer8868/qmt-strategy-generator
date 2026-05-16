---
name: qmt-strategy-generator
description: QMT策略生成技能。当用户说"策略生成"、"生成策略"、"创建策略"、"写个策略"、"策略代码"时自动触发。根据用户需求生成完整的QMT策略代码，包括双均线、布林带、MACD、动量、多因子等策略。
---

# QMT策略生成技能

> 版本：1.0.0
> 适用平台：迅投QMT量化交易平台

---

## 功能特性

- **策略代码生成** - 根据用户需求生成完整的QMT策略代码
- **多策略模板支持** - 双均线、布林带、MACD、动量、多因子等常用策略
- **回测/实盘一体化** - 同时支持回测模型和实盘模型代码生成
- **风控模块集成** - 内置止损止盈、仓位管理等风控功能

---

## 触发条件

当用户描述以下需求时自动触发：

- "帮我生成一个双均线策略"
- "写一个布林带策略代码"
- "创建一个MACD动量策略"
- "生成量化策略代码"
- "帮我写一个QMT策略"
- "策略生成"（任何组合）

---

## 支持的策略类型

### 趋势跟踪类

| 策略 | 说明 | 适用场景 |
|------|------|---------|
| 双均线策略 | 金叉买入，死叉卖出 | 趋势明确的行情 |
| 布林带策略 | 价格触及布林带上下轨交易 | 震荡行情 |
| MACD策略 | MACD金叉死叉信号 | 中期趋势跟踪 |
| 动量策略 | 追涨杀跌 | 强势趋势行情 |

### 多因子类

| 策略 | 说明 | 适用场景 |
|------|------|---------|
| 价值因子 | PE、PB、股息率筛选 | 价值投资 |
| 成长因子 | 营收、利润增速 | 成长股投资 |
| 质量因子 | ROE、毛利率筛选 | 优质企业 |
| 量化选股 | 多因子综合评分 | 组合构建 |

---

## 执行机制

QMT系统提供三种运行机制：

### 1. 逐K线驱动（handlebar）

- 运行开始时，所选周期历史K线从左向右每根触发一次`handlebar`函数
- 盘中时，主图品种每个新分笔数据到达，触发一次`handlebar`函数调用
- **适用场景**：回测和实盘逐K线模拟

### 2. 事件驱动（subscribe）

- 盘中订阅指定品种的分笔数据
- 新分笔到达时，触发指定的回调函数
- **适用场景**：盘中实时行情判断

### 3. 定时任务（run_time）

- 指定固定的时间间隔，持续触发指定的回调函数
- **适用场景**：固定时间间隔判断交易

---

## 策略生成示例

### 用户输入

```
帮我生成一个双均线策略，周期15分钟，用于回测
```

### 输出内容

生成完整的策略代码，包括：

1. **init函数** - 初始化标的选择、均线参数
2. **handlebar函数** - K线遍历逻辑
3. **交易信号** - 买入/卖出条件
4. **风控模块** - 止损止盈（可选）

---

## 参考文档

- `references/overview.md` - QMT系统概述
- `references/execution-mechanisms.md` - 执行机制详解
- `references/strategy-templates.md` - 策略模板库
- `references/api-reference.md` - API速查表
- `references/best-practices.md` - 编码规范和最佳实践
- `references/examples/backtest-example.md` - 回测完整示例
- `references/examples/live-trading-example.md` - 实盘完整示例

---

## 代码规范

1. 脚本编码：`#coding:gbk`（必须放在第一行）
2. **缩进要求：必须使用Tab缩进（禁止使用空格）**
3. **注释要求：所有代码注释必须使用英文，避免中文注释导致乱码**
4. **日志要求：每个函数入口、主要逻辑分支、主要循环内部必须包含print日志，便于追踪执行位置和问题排查**
5. 使用`ContextInfo`对象（可缩写为C）管理状态
6. 实盘模型使用全局变量保存状态，不使用ContextInfo属性

### 日志规范（必须遵守）

每个函数必须包含以下日志：
- **函数入口日志**：在函数第一条实际代码前打印函数开始执行
- **主要分支日志**：if/elif/else分支前打印分支条件
- **循环日志**：for/while循环内部打印当前迭代状态
- **异常日志**：try/except中打印异常信息和上下文
- **函数出口日志**：函数正常返回时打印结果摘要

### 日志格式规范

```python
# Good logging examples
def some_function(C, params):
    """Description"""
    print(f"[some_function] Started with params: {params}")
    
    if condition:
        print(f"[some_function] Condition met, proceeding...")
    else:
        print(f"[some_function] Condition not met, skipping...")
        return None
    
    for i, item in enumerate(items):
        print(f"[some_function] Processing item {i+1}/{len(items)}: {item}")
        # processing logic...
    
    print(f"[some_function] Completed, result: {result}")
    return result

# Bad - missing logging
def some_function(C, params):
    if condition:
        for item in items:
            process(item)  # No logging!
```

### 日志级别分类

| 级别 | 用途 | 示例 |
|------|------|------|
| `[INIT]` | 初始化阶段 | `[INIT] Strategy initialized, max_position: 10` |
| `[HANDLEBAR]` | K线处理 | `[HANDLEBAR] Bar date: 20240101, processing...` |
| `[FACTOR]` | 因子计算 | `[FACTOR] Calculating scores for 300 stocks...` |
| `[TRADE]` | 交易执行 | `[TRADE] Buy signal detected, placing order...` |
| `[ORDER]` | 订单状态 | `[ORDER] Order filled: stock=000001, qty=100` |
| `[ERROR]` | 异常信息 | `[ERROR] Exception in calculate_factor_scores: {e}` |

---

## 注意事项

### 回测模型

- 使用`get_market_data_ex(..., subscribe=False)`读取本地数据
- 撮合规则：指定价格在当前K线高低点间按指定价，超出按收盘价
- 在副图模式执行，不选择主图/主图叠加

### 实盘模型

- 价格不能超过2%价格笼子（股票）
- 数量超过可用时废单
- 使用`passorder(..., quicktrade=2)`立即下单，或`quicktrade=0`逐K线生效
- 实盘撮合以交易所为准

---

*技能版本：1.0.0*