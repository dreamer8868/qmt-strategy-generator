# MACD回测策略 - MiniQMT

## 策略说明

使用MACD指标的金叉死叉信号进行交易：
- **金叉买入**：DIF线从下往上穿过DEA线
- **死叉卖出**：DIF线从上往下穿过DEA线

## 适用场景

- 回测模式
- 日线/分钟线周期
- 中期趋势跟踪

## 完整代码

```python
#coding:gbk

"""
MACD回测策略 - MiniQMT版本
使用talib计算MACD
"""

import numpy as np
import talib
import xtdata
import datetime

class GlobalState():
    pass
G = GlobalState()

def init(context):
    """初始化"""
    G.stock = '000001.SZ'
    G.fast = 12
    G.slow = 26
    G.signal = 9

    # 下载历史数据
    xtdata.download_history_data([G.stock], period='1d')

def handlebar(context, data):
    """K线数据处理"""
    if G.stock not in data:
        return

    close_list = data[G.stock]['close']

    if len(close_list) < G.slow + G.signal:
        return

    # 计算MACD
    dif, dea, macd = talib.MACD(
        close_list,
        fastperiod=G.fast,
        slowperiod=G.slow,
        signalperiod=G.signal
    )

    pre_macd = dif[-2] - dea[-2]
    current_macd = dif[-1] - dea[-1]

    # 获取账户资金
    account = context.get_trade_detail_data('test', 'stock', 'account')
    available_cash = int(account[0].m_dAvailable)

    # 获取持仓
    positions = context.get_trade_detail_data('test', 'stock', 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in positions}
    holding_vol = holdings.get(G.stock, 0)

    # 买入：金叉
    if holding_vol == 0 and pre_macd < 0 and current_macd > 0:
        vol = int(available_cash / close_list[-1] / 100) * 100
        if vol >= 100:
            context.send_order(order_type=23, stock=G.stock, price=-1, volume=vol)

    # 卖出：死叉
    elif holding_vol > 0 and pre_macd > 0 and current_macd < 0:
        context.send_order(order_type=24, stock=G.stock, price=-1, volume=holding_vol)
```

## MACD参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| fast | 12 | 快线EMA周期 |
| slow | 26 | 慢线EMA周期 |
| signal | 9 | Signal线周期 |