# 双均线回测策略 - 大QMT

## 策略说明

通过计算快慢两条均线的交叉来判断买卖信号：
- **金叉买入**：快速线从下往上穿过慢速线
- **死叉卖出**：快速线从上往下穿过慢速线

## 适用场景

- 回测模式
- 日线周期
- 单只股票

## 完整代码

```python
#coding:gbk

"""
双均线回测策略
周期：日线
回测时间：近一年
"""

import pandas as pd
import numpy as np

# 全局状态
class GlobalState():
    pass
G = GlobalState()

def init(C):
    """初始化"""
    # 设置标的
    G.stock = C.stockcode + '.' + C.market
    G.line1 = 10   # 快速线周期
    G.line2 = 20   # 慢速线周期
    G.accountid = "testS"
    G.holding = False
    print(f"双均线回测策略 标的:{G.stock} 快线:{G.line1} 慢线:{G.line2}")

def handlebar(C):
    """每根K线触发"""
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')

    # 获取本地历史数据
    local_data = C.get_market_data_ex(
        ['close'],
        [G.stock],
        end_time=bar_date,
        period=C.period,
        count=max(G.line1, G.line2) + 1,
        subscribe=False
    )
    close_list = list(local_data[G.stock].iloc[:, 0])

    # 数据不足时跳过
    if len(close_list) < max(G.line1, G.line2) + 1:
        print(bar_date, '行情不足 跳过')
        return

    # 计算均线
    line1_mean = np.mean(close_list[-G.line1:])
    line2_mean = np.mean(close_list[-G.line2:])
    print(f"{bar_date} 短均线{round(line1_mean,2)} 长均线{round(line2_mean,2)}")

    # 获取账户资金
    account = get_trade_detail_data(G.accountid, 'stock', 'account')
    if len(account) == 0:
        print('账号未登录')
        return
    available_cash = int(account[0].m_dAvailable)

    # 获取持仓
    positions = get_trade_detail_data(G.accountid, 'stock', 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in positions}
    holding_vol = holdings.get(G.stock, 0)

    # 买入条件：未持仓 且 金叉
    if holding_vol == 0 and line1_mean > line2_mean:
        vol = int(available_cash / close_list[-1] / 100) * 100
        if vol >= 100:
            passorder(23, 1101, G.accountid, G.stock, 5, -1, vol, C)
            print(f"{bar_date} 开仓买入 {vol}股")
            G.holding = True

    # 卖出条件：持仓 且 死叉
    elif holding_vol > 0 and line1_mean < line2_mean:
        passorder(24, 1101, G.accountid, G.stock, 5, -1, holding_vol, C)
        print(f"{bar_date} 平仓卖出 {holding_vol}股")
        G.holding = False
```

## 运行说明

1. 打开QMT客户端
2. 在行情界面选择股票
3. 点击回测按钮
4. 查看回测结果

## 回测参数

| 参数 | 值 |
|------|-----|
| 标的 | 当前选择的主图股票 |
| 周期 | 日线 |
| 快速线 | 10日 |
| 慢速线 | 20日 |
| 初始资金 | 100000 |