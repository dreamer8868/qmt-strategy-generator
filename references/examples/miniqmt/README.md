# MiniQMT 策略示例

> 适用版本：迅投MiniQMT（极简版客户端）

---

## 目录结构

```
miniqmt/
├── README.md              # 本文件
├── double-ma-backtest.md  # 双均线回测策略
├── double-ma-live.md      # 双均线实盘策略
├── macd-backtest.md       # MACD回测策略
├── macd-live.md           # MACD实盘策略
├── tick-subscribe.md      # 分笔数据订阅示例
└── factor-query.md        # 因子查询示例
```

---

## MiniQMT 特点

| 特性 | 说明 |
|------|------|
| 数据获取 | `xtdata.get_market_data_ex()` |
| 交易下单 | `xttrader.send_order()` |
| 运行方式 | 可独立进程运行，也可连接客户端 |
| 环境要求 | Python 3.6+ |
| 内存占用 | 较小（mini客户端） |

---

## 核心API

### 导入模块

```python
from xtquant import xtdata      # 行情数据
from xtquant import xttrader    # 交易接口
from xtquant import xtconstant  # 常量定义
```

### 行情数据

```python
# 获取历史数据
data = xtdata.get_market_data_ex(
    field_list=['close', 'open', 'high', 'low'],
    stock_list=['000001.SZ'],
    period='1d',
    start_time='20230101',
    end_time='20231231',
    count=-1
)

# 订阅实时行情
def on_bar(data):
    print(data)

xtdata.subscribe_quote(['000001.SZ'], on_bar)
```

### 交易下单

```python
# 初始化交易接口
 trader = xttrader.XtQuantTrader()
 session = trader.init()
 acc = trader.login()

# 下单
order_id = trader.send_order(
    stock='000001.SZ',
    price=10.5,
    quantity=100,
    order_type=23,  # 买入
    price_type=4    # 限价
)
```

---

## 策略模板

### 初始化模板

```python
#coding:gbk
import xtdata
import xttrader
import datetime

# 全局状态
class GlobalState():
    pass
G = GlobalState()

def init():
    """初始化函数"""
    G.stock = '000001.SZ'
    G.line1 = 10
    G.line2 = 20

    # 订阅行情
    def on_bar(data):
        handle_bar(data)

    xtdata.subscribe_quote([G.stock], on_bar)
```

### 回调处理模板

```python
def handle_bar(data):
    """K线数据处理"""
    for stock in data:
        bar_data = data[stock]
        close = bar_data['close']

        # 策略逻辑...

        # 下单示例
        if signal == 'buy':
            trader.send_order('buy', G.stock, price, 100)
```

---

## 大QMT vs MiniQMT

| 对比项 | 大QMT | MiniQMT |
|--------|-------|---------|
| 运行环境 | QMT客户端 | 独立/连接客户端 |
| 数据接口 | `C.get_market_data_ex()` | `xtdata.get_market_data_ex()` |
| 交易接口 | `passorder()` | `xttrader.send_order()` |
| 状态管理 | ContextInfo/全局类 | 全局变量 |
| 内存占用 | 较大 | 较小 |
| 适用场景 | 专业量化交易 | 轻量级/嵌入式 |

---

## 注意事项

1. **编码声明**：使用 `#coding:gbk`
2. **数据订阅**：实盘需要先订阅行情
3. **交易权限**：需要先登录账号
4. **错误处理**：建议添加异常捕获
5. **防重机制**：实盘需要实现订单防重