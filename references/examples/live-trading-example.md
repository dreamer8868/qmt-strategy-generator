# 实盘完整示例

## 一、实盘概述

实盘模型指在盘中收取最新的动态行情，即时发送买卖信号到交易所，判断委托状态，需要实时重复报撤的模型。

### 实盘特点

- 接收实时行情
- 撮合以交易所为准
- 股票价格不能超过2%价格笼子
- 需要防重机制

### 运行前准备

1. 在**模型交易界面**执行
2. 选择新建策略交易
3. 添加需要的模型
4. 运行模式可选择模拟或实盘

---

## 二、双均线实盘策略

### 完整代码

```python
#coding:gbk

# 导入包
import pandas as pd
import numpy as np
import datetime

"""
双均线实盘策略
策略说明：通过计算快慢双均线，在金叉时买入，死叉时做卖出
"""

class a():
    pass
A = a()  # 创建空的类的实例，用来保存委托状态


def init(C):
    A.stock = C.stockcode + '.' + C.market  # 品种为模型交易界面选择品种
    A.acct = account  # 账号为模型交易界面选择账号
    A.acct_type = accountType  # 账号类型为模型交易界面选择账号
    A.amount = 10000  # 单笔买入金额，触发买入信号后买入指定金额
    A.line1 = 17   # 快线周期
    A.line2 = 27   # 慢线周期
    A.waiting_list = []  # 未查到委托列表，存在未查到委托情况暂停后续报单，防止超单
    A.buy_code = 23 if A.acct_type == 'STOCK' else 33  # 买卖代码，区分股票与两融账号
    A.sell_code = 24 if A.acct_type == 'STOCK' else 34
    print(f'双均线实盘示例{A.stock} {A.acct} {A.acct_type} 单笔买入金额{A.amount}')


def handlebar(C):
    # 跳过历史K线
    if not C.is_last_bar():
        return

    now = datetime.datetime.now()
    now_time = now.strftime('%H%M%S')

    # 跳过非交易时间
    if now_time < '093000' or now_time > "150000":
        return

    # 检查账号登录
    account = get_trade_detail_data(A.acct, A.acct_type, 'account')
    if len(account) == 0:
        print(f'账号{A.acct} 未登录，请检查')
        return

    account = account[0]
    available_cash = int(account.m_dAvailable)

    # 如果有未查到成交，查询成交
    if A.waiting_list:
        found_list = []
        deals = get_trade_detail_data(A.acct, A.acct_type, 'deal')
        for deal in deals:
            if deal.m_strRemark in A.waiting_list:
                found_list.append(deal.m_strRemark)
        A.waiting_list = [i for i in A.waiting_list if i not in found_list]

    if A.waiting_list:
        print(f"当前有未查到委托 {A.waiting_list}，暂停后续报单")
        return

    # 获取持仓
    holdings = get_trade_detail_data(A.acct, A.acct_type, 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nCanUseVolume for i in holdings}

    # 获取行情数据
    data = C.get_market_data_ex(
        ["close"],
        [A.stock],
        period='1d',
        count=max(A.line1, A.line2) + 1
    )
    close_list = data[A.stock].values

    if len(close_list) < max(A.line1, A.line2) + 1:
        print('行情长度不足(新上市或最近有停牌) 跳过运行')
        return

    # 计算均线
    pre_line1 = np.mean(close_list[-A.line1-1: -1])
    pre_line2 = np.mean(close_list[-A.line2-1: -1])
    current_line1 = np.mean(close_list[-A.line1:])
    current_line2 = np.mean(close_list[-A.line2:])

    # 买入条件：快线上穿慢线，当前无持仓
    vol = int(A.amount / close_list[-1] / 100) * 100  # 买入数量，向下取整到100的整数倍
    if (A.amount < available_cash and vol >= 100 and
        A.stock not in holdings and
        pre_line1 < pre_line2 and current_line1 > current_line2):
        # 下单开仓
        msg = f"双均线实盘 {A.stock} 上穿均线 买入 {vol}股"
        passorder(A.buy_code, 1101, A.acct, A.stock, 14, -1, vol, '双均线实盘', 2, msg, C)
        print(msg)
        A.waiting_list.append(msg)

    # 卖出条件：快线下穿慢线，当前有持仓
    if (A.stock in holdings and holdings[A.stock] > 0 and
        pre_line1 > pre_line2 and current_line1 < current_line2):
        msg = f"双均线实盘 {A.stock} 下穿均线 卖出 {holdings[A.stock]}股"
        passorder(A.sell_code, 1101, A.acct, A.stock, 14, -1, holdings[A.stock], '双均线实盘', 2, msg, C)
        print(msg)
        A.waiting_list.append(msg)
```

---

## 三、MACD实盘策略

### 完整代码

```python
#coding:gbk
import numpy as np
import datetime

"""
MACD实盘策略
MACD金叉买入，死叉卖出
"""

class a():
    pass
A = a()

def init(C):
    A.stock = C.stockcode + '.' + C.market
    A.acct = account
    A.acct_type = accountType
    A.fast = 12    # EMA快线周期
    A.slow = 26    # EMA慢线周期
    A.signal = 9   # Signal线周期
    A.waiting_list = []
    A.buy_code = 23 if A.acct_type == 'STOCK' else 33
    A.sell_code = 24 if A.acct_type == 'STOCK' else 34

    # 使用talib计算MACD
    import talib
    A.talib = talib


def handlebar(C):
    if not C.is_last_bar():
        return

    now = datetime.datetime.now()
    now_time = now.strftime('%H%M%S')

    if now_time < '093000' or now_time > '150000':
        return

    # 检查账号
    account = get_trade_detail_data(A.acct, A.acct_type, 'account')
    if len(account) == 0:
        print(f'账号{A.acct} 未登录')
        return

    # 检查waiting_list
    if A.waiting_list:
        deals = get_trade_detail_data(A.acct, A.acct_type, 'deal')
        found = []
        for deal in deals:
            if deal.m_strRemark in A.waiting_list:
                found.append(deal.m_strRemark)
        A.waiting_list = [i for i in A.waiting_list if i not in found]

    if A.waiting_list:
        print(f"未完成委托 {A.waiting_list}，暂停")
        return

    # 获取持仓
    holdings = get_trade_detail_data(A.acct, A.acct_type, 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nCanUseVolume for i in holdings}

    # 获取数据
    data = C.get_market_data_ex(
        ['close'],
        [A.stock],
        period='1d',
        count=A.slow + A.signal
    )
    close_list = data[A.stock].values

    if len(close_list) < A.slow + A.signal:
        return

    # 计算MACD
    dif, dea, macd = A.talib.MACD(
        close_list,
        fastperiod=A.fast,
        slowperiod=A.slow,
        signalperiod=A.signal
    )

    # 前一根K线的MACD
    pre_dif = dif[-2]
    pre_dea = dea[-2]
    pre_macd = pre_dif - pre_dea

    # 当前MACD
    current_dif = dif[-1]
    current_dea = dea[-1]
    current_macd = current_dif - current_dea

    # 买入：金叉
    if (A.stock not in holdings and
        pre_macd < 0 and current_macd > 0):
        vol = 100
        msg = f"MACD金叉买入 {vol}股"
        passorder(A.buy_code, 1101, A.acct, A.stock, 14, -1, vol, 'MACD策略', 2, msg, C)
        A.waiting_list.append(msg)
        print(msg)

    # 卖出：死叉
    elif (A.stock in holdings and holdings[A.stock] > 0 and
          pre_macd > 0 and current_macd < 0):
        vol = holdings[A.stock]
        msg = f"MACD死叉卖出 {vol}股"
        passorder(A.sell_code, 1101, A.acct, A.stock, 14, -1, vol, 'MACD策略', 2, msg, C)
        A.waiting_list.append(msg)
        print(msg)
```

---

## 四、定时任务实盘策略

### 完整代码

```python
#coding:gbk
import time
import datetime

"""
定时任务实盘策略
每隔一定时间检查市场涨跌，超过阈值时买入
"""

class a():
    pass
A = a()

def init(C):
    A.hsa = C.get_stock_list_in_sector('沪深A股')
    A.vol_dict = {}
    for stock in A.hsa:
        A.vol_dict[stock] = C.get_last_volume(stock)
    A.bought_list = []
    # 每分钟执行一次
    C.run_time("check_market", "1nSecond", "2019-10-14 13:20:00")


def check_market(C):
    t0 = time.time()
    now = datetime.datetime.now()
    full_tick = C.get_full_tick(A.hsa)
    total_market_value = 0
    total_ratio = 0
    count = 0

    for stock in A.hsa:
        if stock not in full_tick:
            continue

        tick = full_tick[stock]
        last_price = tick.get('lastPrice', 0)
        last_close = tick.get('lastClose', 0)

        if last_close == 0:
            continue

        ratio = last_price / last_close - 1

        # 涨幅超过9%且未买过
        if ratio > 0.09 and stock not in A.bought_list:
            msg = f"{now} {stock} 当前涨幅 {ratio:.2%}，买入100股"
            print(msg)
            # 安全起见注释，实际测试时放开
            # passorder(23, 1101, account, stock, 5, -1, 100, '定时策略', 2, msg, C)
            A.bought_list.append(stock)

        market_value = last_price * A.vol_dict.get(stock, 0)
        total_ratio += ratio * market_value
        total_market_value += market_value
        count += 1

    if total_market_value > 0:
        total_ratio /= total_market_value
        total_ratio *= 100
        print(f'{now} 当前A股加权涨幅 {round(total_ratio, 2)}%，函数运行耗时{round(time.time()-t0, 5)}秒')
```

---

## 五、订阅推送实盘策略

### 完整代码

```python
#coding:gbk

class a():
    pass
A = a()
A.bought_list = []


def init(C):
    """初始化订阅"""
    def callback_func(data):
        """行情回调函数"""
        for stock in data:
            current_price = data[stock]['close']
            pre_price = data[stock]['preClose']
            ratio = current_price / pre_price - 1
            print(stock, C.get_stock_name(stock), '当前涨幅', ratio)

            # 涨幅大于0且未买过
            if ratio > 0 and stock not in A.bought_list:
                msg = f"当前涨幅 {ratio:.2%}，大于0，买入100股"
                print(msg)
                # 安全起见注释，实际测试时放开
                # passorder(23, 1101, account, stock, 5, -1, 100, '订阅下单示例', 2, msg, C)
                A.bought_list.append(stock)

    # 订阅行情
    stock_list = ['600000.SH', '000001.SZ']
    for stock in stock_list:
        C.subscribe_quote(stock, period='1d', callback=callback_func)
```

---

## 六、实盘注意事项

### 1. 运行模式

- **模拟信号模式**：显示买卖信号，不实际发出委托
- **实盘交易模式**：策略信号实际发出到交易所

### 2. 账号类型

运行模式的模拟/实盘与账号类型（实盘账号或模拟账号）无关。

### 3. 撮合规则

- 以交易所为准
- 股票价格不能超过2%价格笼子，否则废单
- 数量超过可用时废单

### 4. 常用参数

| 参数 | 值 | 说明 |
|------|-----|------|
| quicktrade | 0 | 逐K线生效（默认） |
| quicktrade | 2 | 立即下单 |
| price_type | 14 | 对手价 |

### 5. 防重机制

实盘必须实现防重机制：
- `waiting_list`：记录未确认委托
- `sent_orders`：记录已发送的股票
- 定期检查委托状态