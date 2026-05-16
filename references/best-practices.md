# QMT编码规范与最佳实践

## 一、代码规范

### 1. 编码格式

**必须**在脚本第一行添加编码声明：

```python
#coding:gbk
```

### 2. 缩进规范

- 全部统一使用4空格或Tab
- 不要混用空格和Tab
- 推荐使用4空格

### 3. 命名规范

| 类型 | 规范 | 示例 |
|------|------|------|
| 类 | 大驼峰 | `class GlobalState:` |
| 函数 | 小写下划线 | `def init(C):` |
| 全局变量 | 大写开头 | `G = GlobalState()` |
| 实例变量 | 大写开头 | `A = a()` |
| 常量 | 全大写下划线 | `MAX_VOLUME = 1000` |

---

## 二、ContextInfo使用规范

### 1. 缩写约定

```python
def init(ContextInfo):  # 可缩写为C
    pass
```

### 2. 不推荐保存的状态

**实盘模型**中，不要用ContextInfo属性保存详细状态：

```python
# ❌ 不推荐
C.stock = '000001.SZ'
C.waiting_list = []

# ✅ 推荐：使用全局变量
class a():
    pass
A = a()
A.stock = '000001.SZ'
A.waiting_list = []
```

### 3. 推荐保存的状态

- 品种代码
- 账号信息
- 参数配置

---

## 三、状态管理

### 1. 全局状态类

```python
class GlobalState():
    pass

G = GlobalState()

def init(C):
    G.waiting_list = []
    G.sent_orders = set()
    G.buy_prices = {}
    G.last_check_time = None
```

### 2. 实例状态类

```python
class a():
    pass

A = a()

def init(C):
    A.stock = C.stockcode + '.' + C.market
    A.acct = account
    A.acct_type = accountType
    A.line1 = 10
    A.line2 = 20
    A.waiting_list = []
```

---

## 四、交易函数规范

### 1. passorder参数规范

```python
# ✅ 正确示例
passorder(23, 1101, account_id, stock, 14, -1, vol, '策略备注', 2, msg, C)
#       买卖类型, 计划类型, 账号ID, 股票, 价格类型, 价格, 数量, 备注, 快速交易, 消息, ContextInfo

# ❌ 错误：使用prType=-1
passorder(23, 1101, accID, code, -1, ...)
```

### 2. 价格类型选择

| 场景 | 推荐价格类型 | 说明 |
|------|-------------|------|
| 限价单 | 4 | 指定价格 |
| 市价单 | 5 | 涨跌停价 |
| 对手价 | 14 | 推荐的实盘价格 |

### 3. 数量规范

```python
# 向下取整到100的整数倍（A股）
vol = int(cash / price / 100) * 100

# 最小单位检查
if vol < 100:
    return  # 不足最小交易单位
```

---

## 五、风控规范

### 1. 止损止盈

```python
def check_stop_loss(C, buy_price, stop_loss_ratio=0.05):
    holdings = get_trade_detail_data(acct, acct_type, 'position')
    # ... 获取持仓和当前价格
    current_price = ...

    profit_ratio = (current_price - buy_price) / buy_price

    if profit_ratio <= -stop_loss_ratio:
        # 止损
        passorder(24, 1101, acct, stock, 14, -1, holding_vol, C)
        return True

    if profit_ratio >= 0.10:  # 10%止盈
        # 止盈
        passorder(24, 1101, acct, stock, 14, -1, holding_vol, C)
        return True

    return False
```

### 2. 防重机制

```python
def init(C):
    G.sent_orders = set()  # 已发送订单的股票集合
    G.waiting_list = []    # 未确认订单列表

def handlebar(C):
    # 检查是否已发送
    if stock in G.sent_orders:
        return

    # 下单
    passorder(...)
    G.sent_orders.add(stock)
    G.waiting_list.append(msg)

    # 检查waiting_list
    deals = get_trade_detail_data(acct, acct_type, 'deal')
    for deal in deals:
        if deal.m_strRemark in G.waiting_list:
            G.waiting_list.remove(deal.m_strRemark)
            G.sent_orders.discard(stock)
```

### 3. 时间控制

```python
def handlebar(C):
    # 每5分钟检查一次
    now = datetime.now()
    if G.last_check_time:
        elapsed = (now - G.last_check_time).total_seconds() / 60
        if elapsed >= 5:
            check_stop_loss(C)
            G.last_check_time = now
    else:
        G.last_check_time = now
```

---

## 六、is_last_bar使用规范

### ❌ 不要这样用

```python
# 不要用is_last_bar()控制止损检查
def handlebar(C):
    if C.is_last_bar():  # 实盘中可能不触发
        check_stop_loss(C)  # 可能漏检
```

### ✅ 推荐这样用

```python
# 用时间/间隔控制止损检查
def handlebar(C):
    now = datetime.now()
    if G.last_check_time:
        elapsed = (now - G.last_check_time).total_seconds() / 60
        if elapsed >= 5:  # 每5分钟检查
            check_stop_loss(C)
            G.last_check_time = now
```

### ✅ 买入逻辑可以用

```python
def handlebar(C):
    # 买入逻辑可以保留is_last_bar()限制
    if not C.is_last_bar():
        return

    # 买入逻辑...
```

---

## 七、账号类型处理

### 自动识别账号类型

```python
def init(C):
    acct_type = accountType  # 模型交易界面选择
    A.buy_code = 23 if acct_type == 'STOCK' else 33
    A.sell_code = 24 if acct_type == 'STOCK' else 34
```

### 账号类型说明

| 账号类型 | 说明 | 买卖代码 |
|----------|------|---------|
| STOCK | 普通股票账号 | 23/24 |
| 两融 | 融资融券账号 | 33/34 |

---

## 八、日志输出

### 建议日志格式

```python
def handlebar(C):
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')

    # 格式：时间 + 操作 + 关键数据
    print(f"{bar_date} 开仓买入 {stock} {vol}股")

    # 调试信息
    print(f"当前持仓: {holdings}")
    print(f"可用资金: {available_cash}")
```

---

## 九、错误处理

### 1. 账号登录检查

```python
def handlebar(C):
    account = get_trade_detail_data(A.acct, A.acct_type, 'account')
    if len(account) == 0:
        print(f'账号{A.acct} 未登录')
        return
```

### 2. 数据长度检查

```python
if len(close_list) < max(line1, line2) + 1:
    print('行情长度不足')
    return
```

### 3. 交易时间检查

```python
now_time = datetime.now().strftime('%H%M%S')
if now_time < '093000' or now_time > '150000':
    return  # 非交易时间不交易
```

---

## 十、禁止事项

1. ❌ 使用`is_last_bar()`控制止损检查
2. ❌ 使用`prType=-1`
3. ❌ 没有`waiting_list`防重机制
4. ❌ 没有止损止盈逻辑
5. ❌ 数量不足100股就下单
6. ❌ 不检查账号登录状态