# MACD回测策略 - 大QMT

## 策略说明

使用MACD指标的金叉死叉信号进行交易：
- **金叉买入**：DIF线从下往上穿过DEA线
- **死叉卖出**：DIF线从上往下穿过DEA线

## 适用场景

- 回测模式
- 日线周期
- 中期趋势跟踪

## 完整代码

```python
#coding:gbk

"""
MACD回测策略
使用talib计算MACD指标
"""

import numpy as np
import talib

class GlobalState():
    pass
G = GlobalState()

def init(C):
    """初始化"""
    G.stock = C.stockcode + '.' + C.market
    G.accountid = "testS"
    # MACD参数
    G.fast = 12    # 快线EMA周期
    G.slow = 26    # 慢线EMA周期
    G.signal = 9    # Signal线周期

    # 使用talib计算MACD
    G.talib = talib

    print(f"MACD回测 标的:{G.stock} 参数:{G.fast}/{G.slow}/{G.signal}")

def handlebar(C):
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')

    # 获取数据
    data = C.get_market_data_ex(
        ['close'],
        [G.stock],
        end_time=bar_date,
        period=C.period,
        count=G.slow + G.signal,
        subscribe=False
    )
    close_list = data[G.stock].values

    if len(close_list) < G.slow + G.signal:
        return

    # 计算MACD
    dif, dea, macd = G.talib.MACD(
        close_list,
        fastperiod=G.fast,
        slowperiod=G.slow,
        signalperiod=G.signal
    )

    # 取当前和前一根K线的值
    pre_dif = dif[-2]
    pre_dea = dea[-2]
    pre_macd = pre_dif - pre_dea

    current_dif = dif[-1]
    current_dea = dea[-1]
    current_macd = current_dif - current_dea

    # 获取账户资金
    account = get_trade_detail_data(G.accountid, 'stock', 'account')
    available_cash = int(account[0].m_dAvailable)

    # 获取持仓
    positions = get_trade_detail_data(G.accountid, 'stock', 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in positions}
    holding_vol = holdings.get(G.stock, 0)

    # 买入条件：金叉且未持仓
    if holding_vol == 0 and pre_macd < 0 and current_macd > 0:
        vol = int(available_cash / close_list[-1] / 100) * 100
        if vol >= 100:
            passorder(23, 1101, G.accountid, G.stock, 5, -1, vol, C)
            print(f"{bar_date} MACD金叉买入 {vol}股")
            C.draw_text(1, 1, '买')

    # 卖出条件：死叉且持仓
    elif holding_vol > 0 and pre_macd > 0 and current_macd < 0:
        passorder(24, 1101, G.accountid, G.stock, 5, -1, holding_vol, C)
        print(f"{bar_date} MACD死叉卖出 {holding_vol}股")
        C.draw_text(1, 1, '卖')
```

## MACD参数说明

| 参数 | 默认值 | 说明 |
|------|--------|------|
| fast | 12 | 快线EMA周期 |
| slow | 26 | 慢线EMA周期 |
| signal | 9 | Signal线周期 |

## 计算公式

- DIF = EMA(close, fast) - EMA(close, slow)
- DEA = EMA(DIF, signal)
- MACD = (DIF - DEA) * 2