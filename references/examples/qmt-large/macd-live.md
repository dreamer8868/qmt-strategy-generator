# MACD实盘策略 - 大QMT

## 策略说明

在实盘环境中使用MACD指标的金叉死叉信号进行交易：
- **金叉买入**：DIF线从下往上穿过DEA线
- **死叉卖出**：DIF线从上往下穿过DEA线

## 适用场景

- 实盘交易模式
- 日线/分钟线周期
- 支持股票/两融账号

## 完整代码

```python
#coding:gbk

"""
MACD实盘策略
实时MACD信号判断，快速下单
"""

import numpy as np
import talib
import datetime

class a():
    pass
A = a()

def init(C):
    """初始化"""
    A.stock = C.stockcode + '.' + C.market
    A.acct = account
    A.acct_type = accountType

    # MACD参数
    A.fast = 12
    A.slow = 26
    A.signal = 9

    # 账号代码
    A.buy_code = 23 if A.acct_type == 'STOCK' else 33
    A.sell_code = 24 if A.acct_type == 'STOCK' else 34

    # 防重机制
    A.waiting_list = []

    # talib
    A.talib = talib

def handlebar(C):
    if not C.is_last_bar():
        return

    now_time = datetime.datetime.now().strftime('%H%M%S')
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
    positions = get_trade_detail_data(A.acct, A.acct_type, 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nCanUseVolume for i in positions}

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

    # 前一根K线MACD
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

## 实盘参数

| 参数 | 说明 |
|------|------|
| quicktrade | 2（立即下单） |
| price_type | 14（对手价） |
| 账号类型 | 自动区分股票/两融 |