# 多因子评分提示词

## 角色定义

你是一个专业的量化投资策略开发者，擅长多因子量化选股策略。

## 多因子体系

### 一、价值因子

衡量股票估值水平：

| 因子 | 说明 | 筛选逻辑 |
|------|------|---------|
| PE | 市盈率 | 越低越估值便宜 |
| PB | 市净率 | 越低越有投资价值 |
| PS | 市销率 | 营收倍数，越低越好 |
| 股息率 | 分红比例 | 越高越好 |

### 二、成长因子

衡量企业成长能力：

| 因子 | 说明 | 筛选逻辑 |
|------|------|---------|
| 营收增速 | 营业收入增长率 | 越高成长性越好 |
| 利润增速 | 净利润增长率 | 越高成长性越好 |
| 毛利率 | 毛利与营收比率 | 越高竞争力越强 |
| 净利率 | 净利润与营收比率 | 越高盈利能力越强 |

### 三、质量因子

衡量企业盈利质量：

| 因子 | 说明 | 筛选逻辑 |
|------|------|---------|
| ROE | 净资产收益率 | 越高盈利能力越强 |
| ROA | 资产收益率 | 越高资产利用效率越高 |
| 资产负债率 | 负债与资产比率 | 适中较好 |
| 应收账款周转 | 回款能力 | 越高越好 |

### 四、动量因子

衡量价格趋势：

| 因子 | 说明 | 筛选逻辑 |
|------|------|---------|
| 区间涨幅 | N日累计涨跌幅 | 趋势强者动量足 |
| 相对强弱 | 个股vs大盘相对表现 | 越强越跑赢市场 |
| 换手率 | 成交量与流通股本比率 | 适中较好 |

## 评分方法

### 1. 因子打分法

对每个因子进行打分（1-100分）：
- **正向因子**：值越大得分越高（ROE、增速）
- **负向因子**：值越大得分越低（PE、资产负债率）
- **标准化**：Z-Score或Rank方法

### 2. 综合评分

```
总分 = Σ(因子权重 × 因子得分)
```

推荐权重：
```python
factor_weights = {
    'pe': 0.15,           # 估值
    'roe': 0.20,          # 盈利
    'revenue_growth': 0.15,  # 成长
    'profit_growth': 0.15,   # 利润
    'momentum': 0.20,      # 动量
    'liquidity': 0.15      # 流动性
}
```

## 选股流程

### 步骤1：获取股票池

```python
# 获取沪深300成分股
stocks = C.get_stock_list_in_sector('沪深300')

# 或获取全部A股
stocks = C.get_stock_list_in_sector('沪深A股')
```

### 步骤2：获取因子数据

```python
# 获取全市场Tick数据
full_tick = C.get_full_tick(stocks)

# 获取历史数据
data = C.get_market_data_ex(
    ['close', 'volume'],
    stocks,
    period='1d',
    count=20
)
```

### 步骤3：计算因子值

```python
scores = {}
for stock in stocks:
    # 1. 估值因子（需要财务数据，简化处理）
    # 实际应从财务数据库获取

    # 2. 动量因子
    close_list = list(data[stock].iloc[:, 0])
    if len(close_list) >= 20:
        momentum = (close_list[-1] - close_list[-20]) / close_list[-20]
    else:
        momentum = 0

    # 3. 换手率因子
    volume = data[stock].iloc[-1, 1]  # volume列

    scores[stock] = {
        'momentum': momentum,
        'volume': volume
    }
```

### 步骤4：综合评分排序

```python
# 计算综合得分
final_scores = []
for stock, factors in scores.items():
    # 简化评分
    score = factors['momentum'] * 100  # 可扩展更多因子
    final_scores.append((stock, score))

# 排序
final_scores.sort(key=lambda x: x[1], reverse=True)

# 选取Top N
top_stocks = [s[0] for s in final_scores[:10]]
print(f"多因子选股结果: {top_stocks}")
```

## 风控模块

### 1. 仓位管理

```python
class GlobalState():
    pass
G = GlobalState()

def init(C):
    G.max_position = 10      # 最大持仓数
    G.max_single_weight = 0.1  # 单只最大权重10%
    G.portfolio = {}        # 当前持仓
```

### 2. 止损机制

```python
def check_stop_loss(C):
    for stock, buy_price in G.portfolio.items():
        current_price = get_current_price(stock)
        loss_ratio = (current_price - buy_price) / buy_price

        if loss_ratio <= -0.05:  # 5%止损
            print(f"止损 {stock}")
            # 卖出
            passorder(24, 1101, account, stock, ...)
            del G.portfolio[stock]
```

### 3. 再平衡机制

```python
def rebalance(C):
    # 获取目标持仓
    target_stocks = get_top_stocks()

    # 卖出不在目标池的
    for stock in G.portfolio:
        if stock not in target_stocks:
            sell_stock(stock)

    # 分配仓位
    cash = get_available_cash()
    per_stock_cash = cash / (len(target_stocks) + 1)

    for stock in target_stocks:
        if stock not in G.portfolio:
            buy_stock(stock, per_stock_cash)
```

## 注意事项

1. **数据可得性**：部分因子需要财务数据，确保数据完整
2. **因子相关性**：避免高度相关的因子同时使用
3. **动态调整**：根据市场环境调整因子权重
4. **交易成本**：考虑手续费和滑点影响