# 双均线回测策略 - MiniQMT

## 策略说明

通过计算快慢两条均线的交叉来判断买卖信号：
- **金叉买入**：快速线从下往上穿过慢速线
- **死叉卖出**：快速线从上往下穿过慢速线

## 适用场景

- 回测模式
- 日线/分钟线周期
- 单只/多只股票

## 完整代码

```python
#coding:gbk

"""
双均线回测策略 - MiniQMT版本
"""

import numpy as np
import pandas as pd
import xtdata
import datetime

# 全局状态
class GlobalState():
    pass
G = GlobalState()

def init(context):
    """初始化"""
    G.stock = '000001.SZ'
    G.line1 = 10   # 快速线周期
    G.line2 = 20   # 慢速线周期
    G.account = "test"
    G.holding = False

    # 下载历史数据
    xtdata.download_history_data([G.stock], period='1d')

def handlebar(context, data):
    """K线数据处理"""
    bar_date = data[G.stock]['time']
    close_list = data[G.stock]['close']

    if len(close_list) < max(G.line1, G.line2) + 1:
        return

    # 计算均线
    line1_mean = np.mean(close_list[-G.line1:])
    line2_mean = np.mean(close_list[-G.line2:])

    # 获取账户资金
    account = context.get_trade_detail_data(G.account, 'stock', 'account')
    available_cash = int(account[0].m_dAvailable)

    # 获取持仓
    positions = context.get_trade_detail_data(G.account, 'stock', 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in positions}
    holding_vol = holdings.get(G.stock, 0)

    # 买入条件
    if holding_vol == 0 and line1_mean > line2_mean:
        vol = int(available_cash / close_list[-1] / 100) * 100
        if vol >= 100:
            context.send_order(
                order_type=23,
                stock=G.stock,
                price=-1,  # 市价
                volume=vol
            )

    # 卖出条件
    elif holding_vol > 0 and line1_mean < line2_mean:
        context.send_order(
            order_type=24,
            stock=G.stock,
            price=-1,
            volume=holding_vol
        )
```

## 运行说明

1. 启动MiniQMT客户端
2. 连接策略交易系统
3. 设置回测参数
4. 执行回测

## 回测参数

| 参数 | 值 |
|------|-----|
| 标的 | 000001.SZ |
| 周期 | 日线 |
| 快速线 | 10日 |
| 慢速线 | 20日 |
| 初始资金 | 100000 |