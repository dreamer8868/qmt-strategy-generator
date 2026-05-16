# 双均线实盘策略 - MiniQMT

## 策略说明

在MiniQMT环境下通过双均线交叉信号进行实盘交易：
- **金叉买入**：快线从下往上穿过慢线
- **死叉卖出**：快线从上往下穿过慢线

## 适用场景

- 实盘交易模式
- 支持股票/两融账号
- 实时行情订阅

## 完整代码

```python
#coding:gbk

"""
双均线实盘策略 - MiniQMT版本
实时行情订阅，信号触发下单
"""

import numpy as np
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
    G.line1 = 17   # 快速线周期
    G.line2 = 27   # 慢速线周期
    G.amount = 10000  # 单笔买入金额
    G.waiting_list = []  # 未确认委托
    G.bought_list = []   # 已买入股票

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

        # 获取历史数据计算均线
    history = xtdata.get_market_data_ex(
        ['close'],
        [stock],
        period='1d',
        count=G.line2 + 1
    )

    if stock not in history or len(history[stock]) < G.line2 + 1:
        return

    close_list = history[stock]['close'].values

    # 计算均线
    pre_line1 = np.mean(close_list[-G.line1-1: -1])
    pre_line2 = np.mean(close_list[-G.line2-1: -1])
    current_line1 = np.mean(close_list[-G.line1:])
    current_line2 = np.mean(close_list[-G.line2:])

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

    # 买入条件：金叉
    if (stock not in G.bought_list and holding_vol == 0 and
        pre_line1 < pre_line2 and current_line1 > current_line2):
        vol = int(G.amount / close / 100) * 100
        if vol >= 100:
            msg = f"双均线金叉买入 {vol}股"
            order_id = trader.send_order(
                stock=stock,
                price=-1,
                volume=vol,
                order_type=23
            )
            G.waiting_list.append(msg)
            print(f"{timestamp} {msg}")

    # 卖出条件：死叉
    elif holding_vol > 0 and pre_line1 > pre_line2 and current_line1 < current_line2:
        msg = f"双均线死叉卖出 {holding_vol}股"
        order_id = trader.send_order(
            stock=stock,
            price=-1,
            volume=holding_vol,
            order_type=24
        )
        G.waiting_list.append(msg)
        print(f"{timestamp} {msg}")
```

## 实盘说明

1. 启动MiniQMT客户端
2. 登录交易账号
3. 运行策略脚本
4. 实时监控交易信号

## 关键API

| API | 说明 |
|-----|------|
| `xtdata.subscribe_quote()` | 订阅实时行情 |
| `xttrader.send_order()` | 发送委托 |
| `trader.get_deal_list()` | 查询成交 |
| `trader.get_position_list()` | 查询持仓 |