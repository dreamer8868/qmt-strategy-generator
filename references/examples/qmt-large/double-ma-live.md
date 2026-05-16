# 双均线实盘策略 - 大QMT

## 策略说明

在实盘环境中通过双均线交叉信号进行买卖：
- **金叉买入**：快线从下往上穿过慢线
- **死叉卖出**：快线从上往下穿过慢线

## 适用场景

- 实盘交易模式
- 日线周期
- 支持股票/两融账号

## 完整代码

```python
#coding:gbk

"""
双均线实盘策略
实时行情判断，快速下单
"""

import numpy as np
import datetime

# 全局状态类
class a():
    pass
A = a()

def init(C):
    """初始化"""
    A.stock = C.stockcode + '.' + C.market
    A.acct = account
    A.acct_type = accountType
    A.amount = 10000  # 单笔买入金额
    A.line1 = 17   # 快线周期
    A.line2 = 27   # 慢线周期
    A.waiting_list = []  # 未确认委托列表
    # 区分股票和两融账号的买卖代码
    A.buy_code = 23 if A.acct_type == 'STOCK' else 33
    A.sell_code = 24 if A.acct_type == 'STOCK' else 34
    print(f'双均线实盘 {A.stock} 账号{A.acct} 类型{A.acct_type} 单笔{A.amount}')

def handlebar(C):
    """逐K线处理"""
    # 只在最后一根K线执行（实盘新分笔到达时触发）
    if not C.is_last_bar():
        return

    now = datetime.datetime.now()
    now_time = now.strftime('%H%M%S')

    # 跳过非交易时间
    if now_time < '093000' or now_time > '150000':
        return

    # 检查账号登录状态
    account = get_trade_detail_data(A.acct, A.acct_type, 'account')
    if len(account) == 0:
        print(f'账号{A.acct} 未登录')
        return

    # 检查并更新waiting_list
    if A.waiting_list:
        deals = get_trade_detail_data(A.acct, A.acct_type, 'deal')
        found_list = []
        for deal in deals:
            if deal.m_strRemark in A.waiting_list:
                found_list.append(deal.m_strRemark)
        A.waiting_list = [i for i in A.waiting_list if i not in found_list]

    if A.waiting_list:
        print(f"当前有未完成委托 {A.waiting_list}，暂停报单")
        return

    # 获取持仓
    positions = get_trade_detail_data(A.acct, A.acct_type, 'position')
    holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID: i.m_nCanUseVolume for i in positions}

    # 获取行情数据
    data = C.get_market_data_ex(
        ['close'],
        [A.stock],
        period='1d',
        count=max(A.line1, A.line2) + 1
    )
    close_list = data[A.stock].values

    if len(close_list) < max(A.line1, A.line2) + 1:
        print('行情长度不足，跳过')
        return

    # 计算均线
    pre_line1 = np.mean(close_list[-A.line1-1: -1])
    pre_line2 = np.mean(close_list[-A.line2-1: -1])
    current_line1 = np.mean(close_list[-A.line1:])
    current_line2 = np.mean(close_list[-A.line2:])

    available_cash = int(account[0].m_dAvailable)
    vol = int(A.amount / close_list[-1] / 100) * 100

    # 买入条件：金叉且未持仓且资金充足
    if (A.amount < available_cash and vol >= 100 and
        A.stock not in holdings and
        pre_line1 < pre_line2 and current_line1 > current_line2):
        msg = f"双均线金叉买入 {vol}股"
        passorder(A.buy_code, 1101, A.acct, A.stock, 14, -1, vol, '双均线实盘', 2, msg, C)
        A.waiting_list.append(msg)
        print(msg)

    # 卖出条件：死叉且有持仓
    if (A.stock in holdings and holdings[A.stock] > 0 and
        pre_line1 > pre_line2 and current_line1 < current_line2):
        vol = holdings[A.stock]
        msg = f"双均线死叉卖出 {vol}股"
        passorder(A.sell_code, 1101, A.acct, A.stock, 14, -1, vol, '双均线实盘', 2, msg, C)
        A.waiting_list.append(msg)
        print(msg)
```

## 实盘说明

1. 在模型交易界面添加策略
2. 选择运行模式（模拟/实盘）
3. 选择账号类型（股票/两融）
4. 点击运行

## 关键参数

| 参数 | 说明 |
|------|------|
| quicktrade=2 | 立即下单，不等待 |
| price_type=14 | 对手价 |
| waiting_list | 防重机制 |