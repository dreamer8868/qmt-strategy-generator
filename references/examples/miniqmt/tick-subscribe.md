# 分笔数据订阅示例 - MiniQMT

## 场景说明

通过订阅股票的分笔数据（Tick Data），实时获取每一笔成交信息，用于高频策略或盘口分析。

## 适用场景

- 盘口分析
- 高频策略
- 套利策略
- 实时监控

## 完整代码

```python
#coding:gbk

"""
分笔数据订阅示例 - MiniQMT
实时获取分笔成交数据
"""

import xtdata
import datetime

# 全局状态
class GlobalState():
    pass
G = GlobalState()

def init(context):
    """初始化"""
    G.stock = '000001.SZ'
    G.last_price = 0
    G.volume = 0
    G.bid_price = []
    G.ask_price = []

    print(f"开始订阅 {G.stock} 分笔数据")

    # 定义回调函数
    def on_tick(data):
        handle_tick(data)

    # 订阅分笔数据
    xtdata.subscribe_quote([G.stock], on_tick, tick_type=1)

def handle_tick(data):
    """分笔数据回调处理"""
    for stock in data:
        tick = data[stock]

        # 提取分笔数据字段
        last_price = tick.get('lastPrice', 0)        # 最新价
        last_volume = tick.get('volume', 0)          # 成交量
        bid_price = tick.get('bidPrice', [])         # 买价
        ask_price = tick.get('askPrice', [])         # 卖价
        bid_vol = tick.get('bidVol', [])              # 买量
        ask_vol = tick.get('askVol', [])              # 卖量

        # 计算买卖盘口
        if bid_price and ask_price:
            spread = ask_price[0] - bid_price[0]
            print(f"时间: {tick.get('time', '')} | "
                  f"最新价: {last_price} | "
                  f"卖一: {ask_price[0]} ({ask_vol[0]}) | "
                  f"买一: {bid_price[0]} ({bid_vol[0]}) | "
                  f"价差: {spread:.2f}")

        # 监测异常波动
        if G.last_price > 0 and abs(last_price - G.last_price) / G.last_price > 0.01:
            print(f"⚠️ 价格异常波动: {G.last_price} -> {last_price}")

        G.last_price = last_price
        G.volume += last_volume
```

## 分笔数据字段说明

| 字段 | 说明 |
|------|------|
| lastPrice | 最新价 |
| lastVolume | 成交量（本期） |
| volume | 累计成交量 |
| bidPrice | 买价列表 |
| askPrice | 卖价列表 |
| bidVol | 买量列表 |
| askVol | 卖量列表 |
| amount | 成交额 |
| time | 时间 |

## 订阅类型

| 类型 | 说明 |
|------|------|
| tick_type=0 | 日线数据 |
| tick_type=1 | 分笔数据 |
| tick_type=2 | 分钟数据 |

## 应用场景

1. **盘口分析**：监测买卖盘口变化
2. **价差套利**：监测价差异常
3. **订单流**：分析大单成交
4. **波动监测**：价格突变预警