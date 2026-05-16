# QMT执行机制详解

QMT系统提供两大类（事件驱动与定时任务），共三种运行机制。

---

## 一、逐K线驱动（handlebar）

### 机制原理

`handlebar`是主图历史K线+盘中订阅推送：

1. **运行开始时**：所选周期历史K线从左向右每根触发一次`handlebar`函数调用
2. **盘中时**：主图品种每个新分笔数据到达，触发一次`handlebar`函数调用

### 盘中分笔驱动，但逐K线生效

系统会暂存当前`handlebar`产生的下单信号。三秒后下一个分笔到达时：
- 如果是新的一分钟K线的第一个分笔，判断上一个分笔为前一根K线最后分笔，将暂存的交易信号发送给交易所
- 如果到达的下一个分笔不是新一根K线的，则判定当前K线未完成，丢弃暂存的交易信号

### 示例

```python
# 1分钟K线情形，每根K线内有20个分笔
# 前19个分笔产生的信号会被丢弃
# 最后一个分笔的信号，会在下一根K线首个分笔到达时，延迟三秒发出
```

---

## 二、事件驱动（subscribe订阅推送）

### 机制原理

盘中订阅指定品种的分笔数据，新分笔到达时，触发指定的回调函数。

### 使用场景

盘中随分笔行情判断交易，实时响应价格变化。

### 代码示例

```python
def init(C):
    def callback_func(data):
        for stock in data:
            current_price = data[stock]['close']
            pre_price = data[stock]['preClose']
            ratio = current_price / pre_price - 1
            print(stock, '当前涨幅', ratio)

    stock_list = ['600000.SH', '000001.SZ']
    for stock in stock_list:
        C.subscribe_quote(stock, period='1d', callback=callback_func)
```

---

## 三、定时任务（run_time）

### 机制原理

指定固定的时间间隔，持续触发指定的回调函数。

### 使用场景

盘中固定时间间隔判断交易，如每日定时买入、定时检查止损等。

### 代码示例

```python
import time
import datetime

class a():
    pass
A = a()

def init(C):
    A.hsa = C.get_stock_list_in_sector('沪深A股')
    A.vol_dict = {}
    for stock in A.hsa:
        A.vol_dict[stock] = C.get_last_volume(stock)
    A.bought_list = []
    # 每1分钟执行一次f函数
    C.run_time("f", "1nSecond", "2019-10-14 13:20:00")

def f(C):
    now = datetime.datetime.now()
    full_tick = C.get_full_tick(A.hsa)
    # 处理逻辑...
```

---

## 四、不同机制匹配场景

| 机制 | 分类 | 特点 | 匹配需求 |
|------|------|------|---------|
| handlebar | 事件驱动 | 同时支持历史回测和盘中可模拟逐K线效果 | 回测、实盘逐K线模拟 |
| subscribe | 事件驱动 | 盘中行情分笔触发函数调用 | 盘中实时行情判断 |
| run_time | 定时任务 | 固定间隔触发调用 | 定时交易、定时风控 |

---

## 五、ContextInfo逐K线保存机制

### 逐K线模式说明

系统自带的ContextInfo做了等待、回退处理，逐K线模式的交易记录可以保存在ContextInfo对象的属性中。

### 重要提示

对于立即下单的模型（quicktrade=2），需要用普通的全局变量（如自定义一个Class）保存委托状态，**不能**存在ContextInfo的属性里。

### 推荐写法

```python
# 使用全局类保存状态
class a():
    pass
A = a()

def init(C):
    A.stock = C.stockcode + '.' + C.market
    A.waiting_list = []  # 未查到委托列表

def handlebar(C):
    # 不能用ContextInfo属性保存详细状态
    # 应该用全局变量A来保存
    if A.waiting_list:
        # 处理未完成委托
        pass
```

---

## 六、is_last_bar()机制

### 回测场景

每根K线都是"最后一根"，所以`is_last_bar()`都返回True。

### 实盘场景

`is_last_bar()`只在特定时刻返回True（可能是收盘时）。

### 注意事项

- **不要**用`is_last_bar()`控制止损/止盈检查
- **应该**用时间判断控制检查频率

### 推荐写法

```python
def handlebar(ContextInfo):
    # 止损监控（每5分钟检查一次）
    now = datetime.now()
    if G.last_check_time:
        elapsed = (now - G.last_check_time).total_seconds() / 60
        if elapsed >= 5:
            check_stop_loss(ContextInfo)
            G.last_check_time = now

    # 买入逻辑（可以保留is_last_bar()限制）
    if not ContextInfo.is_last_bar():
        return

    # 买入逻辑...
```

---

## 七、快速交易参数（quicktrade）

| 值 | 模式 | 说明 |
|----|------|------|
| 0 | 逐K线生效（默认） | 信号暂存，下一根K线首分笔发送 |
| 2 | 立即下单 | 运行后立刻发出委托 |

### 适用场景

- **quicktrade=0**：需要模拟历史逐K线效果，如分钟线策略
- **quicktrade=2**：需要立即成交，如突破策略