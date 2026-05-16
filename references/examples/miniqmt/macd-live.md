# MACD实盘策略 - MiniQMT

## 策略说明

在MiniQMT环境下使用MACD指标进行实盘交易：
- **金叉买入**：DIF线从下往上穿过DEA线
- **死叉卖出**：DIF线从上往下穿过DEA线

## 适用场景

- 实盘交易模式
- 实时行情订阅
- 股票/两融账号

## 完整代码

```python
#coding:gbk

"""
MACD实盘策略 - MiniQMT版本
实时行情订阅，MACD信号触发下单
"""

import numpy as np
import talib
import xtdata
import xttrader
import datetime

# 全局状态
class GlobalState():
    pass
G = GlobalState()

# 初始化交易接口
trader = xttrader.XtQuantTrader()
session = trader.init()
account = trader.login()

def init(context):
    """初始化"""
    G.stock = '000001.SZ'
    G.fast = 12
    G.slow = 26
    G.signal = 9
    G.waiting_list = []
    G.bought_list = []

    # 订阅实时行情
    def on_bar(data):
        handle_bar(data)

    xtdata.subscribe_quote([G.stock], on_bar)

def handle_bar(data):
    """行情回调处理"""
    for stock in data:
        bar_data = data[stock]
        close = bar_data['close']
        timestamp = bar_data['time']

        # 获取历史数据
        history = xtdata.get_market_data_ex(
            ['close'],
            [stock],
            period='1d',
            count=G.slow + G.signal
        )

        if stock not in history or len(history[stock]) < G.slow + G.signal:
            return

        close_list = history[stock]['close'].values

        # 计算MACD
        dif, dea, macd = talib.MACD(
            close_list,
            fastperiod=G.fast,
            slowperiod=G.slow,
            signalperiod=G.signal
        )

        pre_macd = dif[-2] - dea[-2]
        current_macd = dif[-1] - dea[-1]

        # 检查委托状态
        if G.waiting_list:
            deals = trader.get_deal_list()
            for deal in deals:
                if deal.remark in G.waiting_list:
                    G.waiting_list.remove(deal.remark)
                    if deal.direction == 'buy':
                        G.bought_list.append(stock)

        if G.waiting_list:
            return

        # 获取持仓
        positions = trader.get_position_list()
        holdings = {p.stock: p.volume for p in positions}
        holding_vol = holdings.get(stock, 0)

        # 买入：金叉
        if (stock not in G.bought_list and holding_vol == 0 and
            pre_macd < 0 and current_macd > 0):
            vol = 100
            msg = f"MACD金叉买入 {vol}股"
            order_id = trader.send_order(stock=stock, price=-1, volume=vol, order_type=23)
            G.waiting_list.append(msg)
            print(f"{timestamp} {msg}")

        # 卖出：死叉
        elif holding_vol > 0 and pre_macd > 0 and current_macd < 0:
            msg = f"MACD死叉卖出 {holding_vol}股"
            order_id = trader.send_order(stock=stock, price=-1, volume=holding_vol, order_type=24)
            G.waiting_list.append(msg)
            print(f"{timestamp} {msg}")
```

## 实盘关键配置

| 配置 | 说明 |
|------|------|
| 账号登录 | `trader.login()` |
| 行情订阅 | `xtdata.subscribe_quote()` |
| 委托发送 | `trader.send_order()` |
| 状态查询 | `trader.get_deal_list()` |