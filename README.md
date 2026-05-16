# QMT策略生成技能

> 快速生成QMT量化交易策略代码

---

## 安装

本技能已集成到QMT-skills项目中，无需额外安装。

如需独立安装，可复制以下目录到你的skills文件夹：

```
qmt-strategy-generator/
```

---

## 使用方法

### 触发关键词

在对话中输入以下内容即可触发本技能：

- "帮我生成一个双均线策略"
- "写一个布林带策略代码"
- "创建一个MACD策略"
- "生成量化策略"
- "策略生成" + 具体需求

---

## 功能特性

### 1. 策略代码生成

根据你的需求生成完整的QMT策略代码：

| 策略类型 | 说明 |
|---------|------|
| 双均线策略 | 快速线与慢速线交叉信号 |
| 布林带策略 | 价格触及布林带轨道交易 |
| MACD策略 | MACD指标金叉死叉 |
| 动量策略 | 基于涨跌幅动量指标 |
| 多因子策略 | 多因子综合评分选股 |

### 2. 场景支持

- **回测模型**：历史K线遍历，模拟买卖信号
- **实盘模型**：实时行情接收，即时发送委托

### 3. 时间周期

支持多种时间周期：

| 周期 | 说明 |
|------|------|
| 分钟 | 1m, 5m, 15m, 30m |
| 日线 | 日线周期 |
| 周线 | 周线周期 |

---

## 快速开始

### 示例1：生成双均线策略

**输入**：

```
帮我生成一个双均线策略，周期15分钟，用于回测
```

**输出**：完整的双均线回测策略代码，包含：
- `init`初始化函数
- `handlebar` K线处理函数
- 买入/卖出逻辑
- 止损止盈模块（可选）

### 示例2：生成MACD实盘策略

**输入**：

```
生成一个MACD实盘策略，支持两融账号
```

**输出**：完整的MACD实盘策略代码，包含：
- 账号类型自动识别（股票/两融）
- `waiting_list`防重机制
- 实时行情订阅

---

## 策略模板

本技能内置多种策略模板，参考：`references/strategy-templates.md`

---

## API速查

常用QMT函数，参考：`references/api-reference.md`

### 行情数据

```python
# 获取本地行情数据（回测用）
data = C.get_market_data_ex(
    ['close', 'open', 'high', 'low'],
    [stock],
    period='1d',
    count=100,
    subscribe=False
)

# 获取实时行情（实盘用）
data = C.get_market_data_ex(
    ['close'],
    [stock],
    period='1d',
    count=100
)
```

### 账户操作

```python
# 查询账户资金
account = get_trade_detail_data(account_id, account_type, 'account')

# 查询持仓
positions = get_trade_detail_data(account_id, account_type, 'position')

# 下单
passorder(order_type, plan_type, account_id, stock, price_type, price, volume, remark, quicktrade, msg, ContextInfo)
```

### 常用参数

| 函数 | 参数 | 说明 |
|------|------|------|
| passorder | quicktrade=0 | 逐K线生效 |
| passorder | quicktrade=2 | 立即生效 |
| passorder | price_type=14 | 对手价 |
| passorder | order_type=23/24 | 股票买入/卖出 |
| passorder | order_type=33/34 | 两融买入/卖出 |

---

## 参考文档

| 文档 | 内容 |
|------|------|
| `references/overview.md` | QMT系统概述 |
| `references/execution-mechanisms.md` | handlebar/subscribe/run_time机制 |
| `references/strategy-templates.md` | 策略模板库 |
| `references/api-reference.md` | API速查表 |
| `references/best-practices.md` | 编码规范和最佳实践 |
| `references/examples/backtest-example.md` | 回测完整示例 |
| `references/examples/live-trading-example.md` | 实盘完整示例 |

---

## 常见问题

### Q: 回测和实盘代码有什么区别？

**A**：
- 回测：使用`subscribe=False`读取本地数据，撮合规则按K线高低点
- 实盘：实时订阅行情，撮合以交易所为准，需要防重机制

### Q: 如何选择快速下单模式？

**A**：
- `quicktrade=0`：默认逐K线生效，适合模拟历史逐K线效果
- `quicktrade=2`：立即发出委托，不等待不丢弃

### Q: 股票下单需要什么价格类型？

**A**：
- 价格类型4：限价
- 价格类型5：市价（涨跌停价）
- 价格类型14：对手价（推荐）

---

## 免责声明

本技能生成的代码仅供参考学习，实际使用时请根据自身需求修改。量化交易存在风险，请谨慎决策。

---

*如有问题，请参考QMT官方文档或联系券商技术人员*