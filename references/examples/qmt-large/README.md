# 大QMT 策略示例

> 适用版本：迅投QMT极速策略交易系统（完整版）

---

## 目录结构

```
qmt-large/
├── README.md              # 本文件
├── double-ma-backtest.md  # 双均线回测策略
├── double-ma-live.md      # 双均线实盘策略
├── macd-backtest.md       # MACD回测策略
├── macd-live.md           # MACD实盘策略
├── bollinger-backtest.md  # 布林带回测策略
└── momentum-backtest.md   # 动量回测策略
```

---

## 大QMT 特点

| 特性 | 说明 |
|------|------|
| 数据获取 | `C.get_market_data_ex()` |
| 交易下单 | `passorder()` |
| 运行方式 | 需要在QMT客户端中运行 |
| 代码编码 | `#coding:gbk` |
| 状态管理 | 使用 `ContextInfo` 属性或全局类 |

---

## 核心API

### 行情数据

```python
# 获取行情数据
data = C.get_market_data_ex(
    field_list=['close', 'open', 'high', 'low'],
    stock_list=[stock],
    period='1d',
    count=100,
    subscribe=False  # 回测用False，实盘用True
)
```

### 交易下单

```python
passorder(order_type, plan_type, account_id, stock, price_type, price, volume, remark, quicktrade, msg, ContextInfo)
```

### 账号查询

```python
account = get_trade_detail_data(account_id, account_type, 'account')
positions = get_trade_detail_data(account_id, account_type, 'position')
```

---

## 策略模板

### init 函数模板

```python
#coding:gbk

class GlobalState():
    pass
G = GlobalState()

def init(C):
    G.stock = C.stockcode + '.' + C.market
    G.account = "testS"
    G.account_type = 'stock'
    G.line1 = 10
    G.line2 = 20
```

### handlebar 函数模板

```python
def handlebar(C):
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')

    data = C.get_market_data_ex(
        ['close'],
        [G.stock],
        end_time=bar_date,
        period=C.period,
        count=max(G.line1, G.line2) + 1,
        subscribe=False
    )
    close_list = list(data[G.stock].iloc[:, 0])

    if len(close_list) < max(G.line1, G.line2) + 1:
        return

    # 策略逻辑...
```

---

## 注意事项

1. **编码声明**：必须是 `#coding:gbk`，放在文件第一行
2. **回测模式**：使用 `subscribe=False` 获取本地数据
3. **实盘模式**：需要 `waiting_list` 防重机制
4. **账号类型**：区分普通股票账号(STOCK)和两融账号