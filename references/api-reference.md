# QMT API速查表

## 一、行情数据函数

### get_market_data_ex

获取行情数据，支持历史和实时。

```python
data = C.get_market_data_ex(
    field_list,       # 字段列表，如['close', 'open', 'high', 'low']
    stock_list,       # 股票代码列表
    period='1d',      # 周期：'1m', '5m', '15m', '1d'等
    start_time='',    # 开始时间，格式'20230101'
    end_time='',      # 结束时间，格式'20231231'
    count=-1,         # 数量，-1表示全部
    subscribe=True    # 是否订阅实时行情
)
```

**参数说明**：

| 参数 | 类型 | 说明 |
|------|------|------|
| field_list | list | 数据字段 |
| stock_list | list | 股票代码 |
| period | str | K线周期 |
| start_time | str | 开始时间 |
| end_time | str | 结束时间 |
| count | int | 数量，-1表示全部 |
| subscribe | bool | 是否订阅实时 |

**返回**：`dict`，key为股票代码，value为DataFrame

### subscribe_quote

订阅行情。

```python
C.subscribe_quote(stock, period='1d', callback=callback_func)
```

### get_full_tick

获取全Tick数据。

```python
full_tick = C.get_full_tick(stock_list)
```

**返回字段**：

| 字段 | 说明 |
|------|------|
| lastPrice | 最新价 |
| openPrice | 开盘价 |
| highPrice | 最高价 |
| lowPrice | 最低价 |
| lastClose | 昨收价 |
| volume | 成交量 |

### get_stock_name

获取股票名称。

```python
name = C.get_stock_name(stock_code)
```

### get_stock_list_in_sector

获取板块成分股。

```python
stocks = C.get_stock_list_in_sector('沪深300')
```

### get_last_volume

获取指定股票指定周期的最新成交量。

```python
vol = C.get_last_volume(stock)
```

---

## 二、交易函数

### passorder

下单函数。

```python
passorder(order_type, plan_type, account_id, stock, price_type, price, volume, remark, quicktrade, msg, ContextInfo)
```

**参数详解**：

| 参数 | 类型 | 说明 | 示例值 |
|------|------|------|-------|
| order_type | int | 交易类型 | 23(买入)/24(卖出) |
| plan_type | int | 计划类型 | 1101 |
| account_id | str | 账号ID | 'testS' |
| stock | str | 股票代码 | '000001.SZ' |
| price_type | int | 价格类型 | 4/5/14 |
| price | float | 价格 | -1(市价) |
| volume | int | 数量 | 100 |
| remark | str | 备注 | '策略备注' |
| quicktrade | int | 快速交易 | 0/2 |
| msg | str | 委托描述 | '买入信号' |
| ContextInfo | obj | 上下文 | C |

**交易类型(order_type)**：

| 值 | 股票 | 两融 |
|----|------|------|
| 23 | 买入 | 融资买入 |
| 24 | 卖出 | 融券卖出 |
| 33 | 买开(期货) | - |
| 34 | 卖开(期货) | - |

**价格类型(price_type)**：

| 值 | 说明 |
|----|------|
| 4 | 限价 |
| 5 | 市价（涨跌停价） |
| 14 | 对手价 |

**快速交易(quicktrade)**：

| 值 | 说明 |
|----|------|
| 0 | 逐K线生效（默认），信号暂存 |
| 2 | 立即下单，不等待 |

### get_trade_detail_data

查询交易详情。

```python
data = get_trade_detail_data(account_id, account_type, data_type)
```

**数据类型(data_type)**：

| 值 | 说明 | 返回字段 |
|------|------|---------|
| 'account' | 账户资金 | m_dAvailable(可用) |
| 'position' | 持仓 | m_strInstrumentID, m_strExchangeID, m_nVolume |
| 'order' | 委托 | - |
| 'deal' | 成交 | - |

**返回示例**：

```python
# 查询资金
account = get_trade_detail_data('test', 'stock', 'account')
available_cash = int(account[0].m_dAvailable)

# 查询持仓
positions = get_trade_detail_data('test', 'stock', 'position')
holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in positions}
```

---

## 三、系统函数

### timetag_to_datetime

时间戳转日期时间字符串。

```python
date_str = timetag_to_datetime(timetag, format_str)
```

### ContextInfo对象

| 属性/方法 | 说明 |
|----------|------|
| C.stockcode | 股票代码 |
| C.market | 市场代码 |
| C.period | 当前周期 |
| C.barpos | 当前K线位置 |
| C.is_last_bar() | 是否最后一根K线 |
| C.get_bar_timetag(pos) | 获取K线时间戳 |
| C.draw_text() | 绘制文字 |

---

## 四、run_time定时函数

设置定时任务。

```python
C.run_time(func_name, period_str, start_time)
```

**周期格式**：

| 格式 | 说明 |
|------|------|
| '1nSecond' | 1秒 |
| '1nMinute' | 1分钟 |
| '1nHour' | 1小时 |
| '1nDay' | 1天 |

---

## 五、常用代码模板

### 获取持仓

```python
positions = get_trade_detail_data(account_id, account_type, 'position')
holdings = {}
for i in positions:
    key = i.m_strInstrumentID + '.' + i.m_strExchangeID
    holdings[key] = i.m_nVolume
holding_vol = holdings.get(stock, 0)
```

### 格式化价格

```python
vol = int(cash / price / 100) * 100  # 向下取整到100的整数倍
```

### 获取当前时间

```python
import datetime
now = datetime.datetime.now()
now_time = now.strftime('%H%M%S')
```

### 判断交易时间

```python
if now_time < '093000' or now_time > '150000':
    return  # 非交易时间
```

---

## 六、订单状态管理

### waiting_list防重机制

```python
class a():
    pass
A = a()

def init(C):
    A.waiting_list = []
    A.sent_orders = set()

def handlebar(C):
    # 下单时
    if stock not in A.sent_orders:
        passorder(...)
        A.sent_orders.add(stock)
        A.waiting_list.append(msg)

    # 检查委托状态
    if A.waiting_list:
        deals = get_trade_detail_data(acct, acct_type, 'deal')
        found_list = []
        for deal in deals:
            if deal.m_strRemark in A.waiting_list:
                found_list.append(deal.m_strRemark)
        A.waiting_list = [i for i in A.waiting_list if i not in found_list]
```