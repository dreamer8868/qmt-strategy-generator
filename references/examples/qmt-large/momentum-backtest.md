# 动量回测策略 - 大QMT

## 策略说明

基于N日动量信号的追涨杀跌策略：
- **买入**：N日涨幅超过阈值（追涨）
- **卖出**：N日跌幅超过阈值（杀跌）

## 适用场景

- 回测模式
- 日线周期
- 趋势明显的行情

## 完整代码

```python
#coding:gbk

"""
动量回测策略
追涨杀跌，基于N日收益率
"""

import numpy as np

class GlobalState():
    pass
G = GlobalState()

def init(C):
    """初始化"""
    G.stock = C.stockcode + '.' + C.market
    G.accountid = "testS"
    G.lookback = 20        # 计算周期
    G.buy_threshold = 0.05  # 买入阈值5%
    G.sell_threshold = -0.03  # 卖出阈值-3%
    print(f"动量回测 标的:{G.stock} 周期:{G.lookback} 买阈:{G.buy_threshold} 卖阈:{G.sell_threshold}")

def handlebar(C):
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')

    # 获取数据
    data = C.get_market_data_ex(
        ['close'],
        [G.stock],
        end_time=bar_date,
        period=C.period,
        count=G.lookback + 1,
        subscribe=False
    )
    close_list = list(data[G.stock].iloc[:, 0])

    if len(close_list) < G.lookback + 1:
        return

    # 计算动量（收益率）
    momentum = (close_list[-1] - close_list[-G.lookback]) / close_list[-G.lookback]

    # 获取资金和持仓
    account = get_trade_detail_data(G.accountid, 'stock', 'account')
    available_cash = int(account[0].m_dAvailable)

    positions = get_trade_detail_data(G.accountid, 'stock', 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in positions}
    holding_vol = holdings.get(G.stock, 0)

    # 买入：动量超过阈值（追涨）
    if holding_vol == 0 and momentum > G.buy_threshold:
        vol = int(available_cash / close_list[-1] / 100) * 100
        if vol >= 100:
            passorder(23, 1101, G.accountid, G.stock, 5, -1, vol, C)
            print(f"{bar_date} 动量买入 涨幅{momentum:.2%} 数量{vol}")

    # 卖出：动量低于阈值（杀跌）
    elif holding_vol > 0 and momentum < G.sell_threshold:
        passorder(24, 1101, G.accountid, G.stock, 5, -1, holding_vol, C)
        print(f"{bar_date} 动量卖出 跌幅{momentum:.2%} 数量{holding_vol}")
```

## 动量策略参数

| 参数 | 说明 |
|------|------|
| lookback | 计算周期（默认20日） |
| buy_threshold | 买入阈值（默认5%） |
| sell_threshold | 卖出阈值（默认-3%） |

## 策略特点

- 追涨：在强势股票中寻找机会
- 杀跌：及时止损，避免更大的亏损
- 适合趋势明显的行情