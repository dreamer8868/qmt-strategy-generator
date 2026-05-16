# 回测完整示例

## 一、回测概述

回测是指在历史K线上，自左向右逐根遍历K线，以模拟的资金账号记录每日的买卖信号、持仓盈亏，最终展示策略在历史上的净值走势结果。

### 回测特点

- 遍历固定的历史数据
- 使用`get_market_data_ex(..., subscribe=False)`读取本地行情
-撮合规则：指定价格在K线高低点间按指定价，超出按收盘价
- 以副图模式执行

---

## 二、双均线回测策略

### 完整代码

```python
#coding:gbk

# 导入常用库
import pandas as pd
import numpy as np
import talib

"""
双均线回测策略
策略说明：通过计算快慢双均线，在金叉时买入，死叉时卖出
周期：日线
回测时间范围：近一年
"""

# 全局状态
class GlobalState():
    pass
G = GlobalState()

def init(C):
    """初始化"""
    # 设置测试标的为主图品种
    C.stock = C.stockcode + '.' + C.market
    # line1和line2分别为两条均线期数
    C.line1 = 10   # 快线参数
    C.line2 = 20   # 慢线参数
    # accountid为测试的ID，回测模式资金账号可以填任意字符串
    C.accountid = "testS"
    # 全局状态初始化
    G.holding = False

def handlebar(C):
    """每根K线触发"""
    # 当前K线日期
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')

    # 回测不需要订阅最新行情，使用本地数据速度更快
    # 指定subscribe参数为否
    # 如果回测多个品种，需要先下载对应周期历史数据
    local_data = C.get_market_data_ex(
        ['close'],
        [C.stock],
        end_time=bar_date,
        period=C.period,
        count=max(C.line1, C.line2) + 1,
        subscribe=False
    )
    close_list = list(local_data[C.stock].iloc[:, 0])

    # 行情不足时跳过
    if len(close_list) < max(C.line1, C.line2) + 1:
        print(bar_date, '行情不足 跳过')
        return

    # 计算均线
    line1_mean = round(np.mean(close_list[-C.line1:]), 2)
    line2_mean = round(np.mean(close_list[-C.line2:]), 2)
    print(f"{bar_date} 短均线{line1_mean} 长均线{line2_mean}")

    # 获取账户资金
    account = get_trade_detail_data('test', 'stock', 'account')
    account = account[0]
    available_cash = int(account.m_dAvailable)

    # 获取持仓
    holdings = get_trade_detail_data('test', 'stock', 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in holdings}
    holding_vol = holdings.get(C.stock, 0)

    # 买入条件：目前未持仓，同时快线穿过慢线（金叉）
    if holding_vol == 0 and line1_mean > line2_mean:
        vol = int(available_cash / close_list[-1] / 100) * 100
        if vol >= 100:
            # 下单开仓
            passorder(23, 1101, C.accountid, C.stock, 5, -1, vol, C)
            print(f"{bar_date} 开仓")
            C.draw_text(1, 1, '开')

    # 卖出条件：目前持仓中，同时快线下穿慢线（死叉）
    elif holding_vol > 0 and line1_mean < line2_mean:
        # 状态变更为未持仓
        G.holding = False
        # 下单平仓
        passorder(24, 1101, C.accountid, C.stock, 5, -1, holding_vol, C)
        print(f"{bar_date} 平仓")
        C.draw_text(1, 1, '平')
```

---

## 三、布林带回测策略

### 完整代码

```python
#coding:gbk
import numpy as np

"""
布林带回测策略
策略说明：价格触及布林带下轨买入，触及上轨卖出
"""

class GlobalState():
    pass
G = GlobalState()

def init(C):
    C.stock = C.stockcode + '.' + C.market
    C.n = 20       # 布林带周期
    C.k = 2        # 标准差倍数
    C.accountid = "testS"

def handlebar(C):
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')

    # 获取数据
    data = C.get_market_data_ex(
        ['close', 'high', 'low'],
        [C.stock],
        end_time=bar_date,
        period=C.period,
        count=C.n + 1,
        subscribe=False
    )
    close_list = list(data[C.stock].iloc[:, 0])

    if len(close_list) < C.n + 1:
        return

    # 计算布林带
    ma = np.mean(close_list[-C.n:])
    std = np.std(close_list[-C.n:])
    upper = ma + C.k * std
    lower = ma - C.k * std

    current_price = close_list[-1]

    # 获取资金和持仓
    account = get_trade_detail_data('test', 'stock', 'account')
    available_cash = int(account[0].m_dAvailable)

    holdings = get_trade_detail_data('test', 'stock', 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in holdings}
    holding_vol = holdings.get(C.stock, 0)

    # 买入：价格触及布林带下轨
    if holding_vol == 0 and current_price <= lower:
        vol = int(available_cash / current_price / 100) * 100
        if vol >= 100:
            passorder(23, 1101, C.accountid, C.stock, 5, -1, vol, C)
            print(f"{bar_date} 布林带下轨买入，价格{current_price}")

    # 卖出：价格触及布林带上轨
    elif holding_vol > 0 and current_price >= upper:
        passorder(24, 1101, C.accountid, C.stock, 5, -1, holding_vol, C)
        print(f"{bar_date} 布林带上轨卖出，价格{current_price}")
```

---

## 四、动量策略回测

### 完整代码

```python
#coding:gbk
import numpy as np

"""
动量策略回测
策略说明：N日涨幅超过阈值时买入，跌超阈值时卖出
"""

class GlobalState():
    pass
G = GlobalState()

def init(C):
    C.stock = C.stockcode + '.' + C.market
    C.lookback = 20        # 计算周期
    C.buy_threshold = 0.05   # 买入阈值5%
    C.sell_threshold = -0.03 # 卖出阈值-3%
    C.accountid = "testS"

def handlebar(C):
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')

    data = C.get_market_data_ex(
        ['close'],
        [C.stock],
        end_time=bar_date,
        period=C.period,
        count=C.lookback + 1,
        subscribe=False
    )
    close_list = list(data[C.stock].iloc[:, 0])

    if len(close_list) < C.lookback + 1:
        return

    # 计算动量（收益率）
    momentum = (close_list[-1] - close_list[-C.lookback]) / close_list[-C.lookback]

    # 获取资金和持仓
    account = get_trade_detail_data('test', 'stock', 'account')
    available_cash = int(account[0].m_dAvailable)

    holdings = get_trade_detail_data('test', 'stock', 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nVolume for i in holdings}
    holding_vol = holdings.get(C.stock, 0)

    # 买入：动量超过阈值（追涨）
    if holding_vol == 0 and momentum > C.buy_threshold:
        vol = int(available_cash / close_list[-1] / 100) * 100
        if vol >= 100:
            passorder(23, 1101, C.accountid, C.stock, 5, -1, vol, C)
            print(f"{bar_date} 动量买入，涨幅{momentum:.2%}")

    # 卖出：动量低于阈值（杀跌）
    elif holding_vol > 0 and momentum < C.sell_threshold:
        passorder(24, 1101, C.accountid, C.stock, 5, -1, holding_vol, C)
        print(f"{bar_date} 动量卖出，跌幅{momentum:.2%}")
```

---

## 五、回测注意事项

### 1. 数据准备

首次回测前需要：
1. 下载历史行情（操作 → 数据管理 → 补充行情）
2. 选择回测周期和板块
3. 设置每日定时更新

### 2. 运行回测

1. 在行情界面K线下点击回测
2. 以当前K线的周期、品种为准
3. 必须以**副图模式**执行，不选择主图/主图叠加

### 3. 结果分析

关注指标：
- 收益率
- 最大回撤
- 夏普比率
- 胜率

### 4. 撮合规则

- 指定价格在当前K线高低点间：按指定价格撮合
- 超出高低点：按当前K线收盘价撮合
- 委托数量大于可用数量：按可用数量撮合