# 布林带回测策略 - 大QMT

## 策略说明

使用布林带指标进行高抛低吸：
- **买入**：价格触及布林带下轨
- **卖出**：价格触及布林带上轨

## 适用场景

- 回测模式
- 日线/分钟线周期
- 震荡行情

## 完整代码

```python
#coding:gbk

"""
布林带回测策略
价格触及布林带上下轨交易
"""

import numpy as np

class GlobalState():
    pass
G = GlobalState()

def init(C):
    """初始化"""
    G.stock = C.stockcode + '.' + C.market
    G.accountid = "testS"
    G.n = 20       # 布林带周期
    G.k = 2        # 标准差倍数
    print(f"布林带回测 标的:{G.stock} 周期:{G.n} 倍数:{G.k}")

def handlebar(C):
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')

    # 获取数据
    data = C.get_market_data_ex(
        ['close', 'high', 'low'],
        [G.stock],
        end_time=bar_date,
        period=C.period,
        count=G.n + 1,
        subscribe=False
    )
    close_list = list(data[G.stock].iloc[:, 0])

    if len(close_list) < G.n + 1:
        return

    # 计算布林带
    ma = np.mean(close_list[-G.n:])
    std = np.std(close_list[-G.n:])
    upper = ma + G.k * std   # 上轨
    lower = ma - G.k * std   # 下轨

    current_price = close_list[-1]

    # 获取资金和持仓
    account = get_trade_detail_data(G.accountid, 'stock', 'account')
    available_cash = int(account[0].m_dAvailable)

    positions = get_trade_detail_data(G.accountid, 'stock', 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in positions}
    holding_vol = holdings.get(G.stock, 0)

    # 买入：价格触及布林带下轨
    if holding_vol == 0 and current_price <= lower:
        vol = int(available_cash / current_price / 100) * 100
        if vol >= 100:
            passorder(23, 1101, G.accountid, G.stock, 5, -1, vol, C)
            print(f"{bar_date} 布林带下轨买入 价格{current_price} 数量{vol}")

    # 卖出：价格触及布林带上轨
    elif holding_vol > 0 and current_price >= upper:
        passorder(24, 1101, G.accountid, G.stock, 5, -1, holding_vol, C)
        print(f"{bar_date} 布林带上轨卖出 价格{current_price} 数量{holding_vol}")
```

## 布林带参数

| 参数 | 说明 |
|------|------|
| n | 计算周期（默认20） |
| k | 标准差倍数（默认2） |

## 计算公式

- 中轨 = MA(N日收盘价)
- 上轨 = 中轨 + K × 标准差
- 下轨 = 中轨 - K × 标准差