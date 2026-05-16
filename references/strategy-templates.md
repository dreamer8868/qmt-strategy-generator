# 策略模板库

## 一、双均线策略

### 策略原理

- **买入信号**：快速线上穿慢速线（金叉）
- **卖出信号**：快速线下穿慢速线（死叉）

### 回测模板

```python
#coding:gbk
import pandas as pd
import numpy as np

"""
双均线回测策略
通过计算快慢双均线，在金叉时买入，死叉时卖出
"""

def init(C):
    C.stock = C.stockcode + '.' + C.market
    C.line1 = 10  # 快线参数
    C.line2 = 20  # 慢线参数
    C.accountid = "testS"

def handlebar(C):
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')
    local_data = C.get_market_data_ex(
        ['close'], [C.stock],
        end_time=bar_date, period=C.period,
        count=max(C.line1, C.line2), subscribe=False
    )
    close_list = list(local_data[C.stock].iloc[:, 0])

    if len(close_list) < 1:
        print(bar_date, '行情不足 跳过')
        return

    line1_mean = round(np.mean(close_list[-C.line1:]), 2)
    line2_mean = round(np.mean(close_list[-C.line2:]), 2)

    account = get_trade_detail_data('test', 'stock', 'account')
    account = account[0]
    available_cash = int(account.m_dAvailable)

    holdings = get_trade_detail_data('test', 'stock', 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in holdings}
    holding_vol = holdings.get(C.stock, 0)

    if holding_vol == 0 and line1_mean > line2_mean:
        vol = int(available_cash / close_list[-1] / 100) * 100
        passorder(23, 1101, C.accountid, C.stock, 5, -1, vol, C)
        print(f"{bar_date} 开仓")

    elif holding_vol > 0 and line1_mean < line2_mean:
        passorder(24, 1101, C.accountid, C.stock, 5, -1, holding_vol, C)
        print(f"{bar_date} 平仓")
```

---

## 二、布林带策略

### 策略原理

- **买入信号**：价格触及布林带下轨
- **卖出信号**：价格触及布林带上轨或止损

### 回测模板

```python
#coding:gbk
import numpy as np

"""
布林带策略
价格触及布林带下轨买入，触及上轨卖出
"""

def init(C):
    C.stock = C.stockcode + '.' + C.market
    C.n = 20      # 布林带周期
    C.k = 2       # 标准差倍数
    C.accountid = "testS"

def handlebar(C):
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')
    data = C.get_market_data_ex(
        ['close', 'high', 'low'], [C.stock],
        end_time=bar_date, period=C.period,
        count=C.n + 1, subscribe=False
    )
    close_list = list(data[C.stock].iloc[:, 0])

    if len(close_list) < C.n + 1:
        return

    # 计算布林带
    ma = np.mean(close_list[-C.n:])
    std = np.std(close_list[-C.n:])
    upper = ma + C.k * std
    lower = ma - C.k * std

    current_price = close_list[-1]

    account = get_trade_detail_data('test', 'stock', 'account')
    available_cash = int(account[0].m_dAvailable)

    holdings = get_trade_detail_data('test', 'stock', 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in holdings}
    holding_vol = holdings.get(C.stock, 0)

    # 买入条件：价格触及下轨
    if holding_vol == 0 and current_price <= lower:
        vol = int(available_cash / current_price / 100) * 100
        if vol >= 100:
            passorder(23, 1101, C.accountid, C.stock, 5, -1, vol, C)
            print(f"{bar_date} 布林带下轨买入")

    # 卖出条件：价格触及上轨
    elif holding_vol > 0 and current_price >= upper:
        passorder(24, 1101, C.accountid, C.stock, 5, -1, holding_vol, C)
        print(f"{bar_date} 布林带上轨卖出")
```

---

## 三、MACD策略

### 策略原理

- **买入信号**：MACD金叉（DIF上穿DEA）
- **卖出信号**：MACD死叉（DIF下穿DEA）

### 实盘模板

```python
#coding:gbk
import numpy as np
import datetime

"""
MACD实盘策略
"""

class a():
    pass
A = a()

def init(C):
    A.stock = C.stockcode + '.' + C.market
    A.acct = account
    A.acct_type = accountType
    A.fast = 12   # 快线周期
    A.slow = 26   # 慢线周期
    A.signal = 9  # 信号线周期
    A.waiting_list = []
    A.buy_code = 23 if A.acct_type == 'STOCK' else 33
    A.sell_code = 24 if A.acct_type == 'STOCK' else 34

def handlebar(C):
    if not C.is_last_bar():
        return

    now = datetime.datetime.now()
    now_time = now.strftime('%H%M%S')
    if now_time < '093000' or now_time > '150000':
        return

    account = get_trade_detail_data(A.acct, A.acct_type, 'account')
    if len(account) == 0:
        print(f'账号{A.acct} 未登录')
        return

    data = C.get_market_data_ex(
        ['close'], [A.stock],
        period='1d', count=A.slow + A.signal + 1
    )
    close_list = data[A.stock].values

    if len(close_list) < A.slow + A.signal + 1:
        return

    # 计算EMA
    ema_fast = close_list[-A.fast:]
    ema_slow = close_list[-A.slow:]
    dif = np.mean(ema_fast) - np.mean(ema_slow)
    # 简化MACD计算，实际应使用talib

    holdings = get_trade_detail_data(A.acct, A.acct_type, 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in holdings}
    holding_vol = holdings.get(A.stock, 0)

    # 买入逻辑（简化版）
    if holding_vol == 0 and dif > 0:
        vol = 100
        msg = f"MACD 金叉买入 {vol}股"
        passorder(A.buy_code, 1101, A.acct, A.stock, 14, -1, vol, 'MACD策略', 2, msg, C)
        A.waiting_list.append(msg)

    # 卖出逻辑（简化版）
    elif holding_vol > 0 and dif < 0:
        msg = f"MACD 死叉卖出 {holding_vol}股"
        passorder(A.sell_code, 1101, A.acct, A.stock, 14, -1, holding_vol, 'MACD策略', 2, msg, C)
        A.waiting_list.append(msg)
```

---

## 四、动量策略

### 策略原理

- **买入信号**：N日涨幅超过阈值
- **卖出信号**：N日跌幅超过阈值或动能耗尽

### 模板

```python
#coding:gbk
import numpy as np

"""
动量策略
追涨杀跌，涨跌幅超过阈值时入场/出场
"""

def init(C):
    C.stock = C.stockcode + '.' + C.market
    C.lookback = 20      # 看向后计算周期
    C.threshold = 0.05   # 涨跌幅阈值5%
    C.accountid = "testS"

def handlebar(C):
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')
    data = C.get_market_data_ex(
        ['close'], [C.stock],
        end_time=bar_date, period=C.period,
        count=C.lookback + 1, subscribe=False
    )
    close_list = list(data[C.stock].iloc[:, 0])

    if len(close_list) < C.lookback + 1:
        return

    momentum = (close_list[-1] - close_list[-C.lookback]) / close_list[-C.lookback]

    account = get_trade_detail_data('test', 'stock', 'account')
    available_cash = int(account[0].m_dAvailable)

    holdings = get_trade_detail_data('test', 'stock', 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in holdings}
    holding_vol = holdings.get(C.stock, 0)

    # 买入：动量超过阈值（追涨）
    if holding_vol == 0 and momentum > C.threshold:
        vol = int(available_cash / close_list[-1] / 100) * 100
        if vol >= 100:
            passorder(23, 1101, C.accountid, C.stock, 5, -1, vol, C)
            print(f"{bar_date} 动量买入，涨幅{momentum:.2%}")

    # 卖出：动量低于负阈值（杀跌）
    elif holding_vol > 0 and momentum < -C.threshold:
        passorder(24, 1101, C.accountid, C.stock, 5, -1, holding_vol, C)
        print(f"{bar_date} 动量卖出，跌幅{momentum:.2%}")
```

---

## 五、风控模板

### 止损止盈

```python
#coding:gbk

class GlobalState():
    pass
G = GlobalState()

def init(C):
    G.stock = C.stockcode + '.' + C.market
    G.buy_price = 0      # 买入价格
    G.stop_loss = 0.05   # 止损比例5%
    G.take_profit = 0.10 # 止盈比例10%
    G.waiting_list = []

def handlebar(C):
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')

    # 检查止损止盈
    if G.buy_price > 0:
        account = get_trade_detail_data('test', 'stock', 'account')
        holdings = get_trade_detail_data('test', 'stock', 'position')
        holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in holdings}
        holding_vol = holdings.get(G.stock, 0)

        if holding_vol > 0:
            data = C.get_market_data_ex(['close'], [G.stock], period='1d', count=1)
            current_price = data[G.stock].iloc[-1, 0]

            # 计算收益率
            profit_ratio = (current_price - G.buy_price) / G.buy_price

            # 止损
            if profit_ratio <= -G.stop_loss:
                print(f"{bar_date} 止损出局，收益率{profit_ratio:.2%}")
                passorder(24, 1101, 'test', G.stock, 5, -1, holding_vol, C)
                G.buy_price = 0

            # 止盈
            elif profit_ratio >= G.take_profit:
                print(f"{bar_date} 止盈出局，收益率{profit_ratio:.2%}")
                passorder(24, 1101, 'test', G.stock, 5, -1, holding_vol, C)
                G.buy_price = 0
```

---

## 六、多因子选股模板

### 策略原理

多因子综合评分，包括价值、成长、质量等多个维度。

### 模板

```python
#coding:gbk
import pandas as pd

"""
多因子选股策略
综合评分：价值因子 + 成长因子 + 质量因子
"""

class a():
    pass
A = a()

def init(C):
    A.stocks = C.get_stock_list_in_sector('沪深A股')
    A.factor_weights = {
        'pe': 0.3,      # 市盈率因子权重
        'roe': 0.3,     # ROE因子权重
        'revenue_growth': 0.2,  # 营收增速权重
        'profit_growth': 0.2   # 利润增速权重
    }

def handlebar(C):
    if not C.is_last_bar():
        return

    # 获取全市场数据
    full_tick = C.get_full_tick(A.stocks)

    scores = {}
    for stock in A.stocks:
        if stock not in full_tick:
            continue

        tick = full_tick[stock]
        # 简化评分，实际应获取财务数据
        score = 0
        # ... 计算各因子得分

        if score > 0:
            scores[stock] = score

    # 选取评分最高的10只
    top_stocks = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:10]
    print(f"今日多因子选股: {[s[0] for s in top_stocks]}")
```