# 因子查询示例 - MiniQMT

## 场景说明

通过MiniQMT的因子接口查询股票的多因子数据，用于量化选股和因子分析。

## 适用场景

- 多因子选股
- 因子分析
- Alpha策略
- 风控模型

## 完整代码

```python
#coding:gbk

"""
因子查询示例 - MiniQMT
查询股票多因子数据
"""

import xtdata
import datetime

# 全局状态
class GlobalState():
    pass
G = GlobalState()

def init(context):
    """初始化"""
    G.stock_list = ['000001.SZ', '000002.SZ', '600000.SH']
    G.factor_list = ['pe', 'pb', 'ps', 'pcf', 'roe', 'roa', 'gross_margin']
    G.start_date = '20230101'
    G.end_date = '20231231'

    print(f"开始查询因子数据...")
    query_factors()

def query_factors():
    """查询因子数据"""
    # 获取板块成分股
    sector_stocks = xtdata.get_stock_list_in_sector('沪深300')
    print(f"沪深300成分股数量: {len(sector_stocks)}")

    # 批量获取多只股票的因子数据
    factor_data = xtdata.get_factor_values(
        stock_list=sector_stocks[:10],  # 取前10只
        factor_list=['pe', 'pb', 'roe', 'gross_margin'],
        start_time=G.start_date,
        end_time=G.end_date
    )

    if factor_data is not None:
        for stock, factors in factor_data.items():
            print(f"\n股票: {stock}")
            for factor_name, values in factors.items():
                print(f"  {factor_name}: {values[-1] if len(values) > 0 else 'N/A'}")

def get_stock_factors(stock, date):
    """获取单只股票的因子值"""
    factor_list = ['pe', 'pb', 'ps', 'pcf']

    data = xtdata.get_factor_values(
        stock_list=[stock],
        factor_list=factor_list,
        start_time=date,
        end_time=date
    )

    if data and stock in data:
        return data[stock]

    return None

def analyze_factors():
    """因子分析示例"""
    stocks = xtdata.get_stock_list_in_sector('沪深300')

    # 获取估值因子
    valuation = xtdata.get_factor_values(
        stock_list=stocks,
        factor_list=['pe', 'pb', 'ps'],
        start_time='20231231',
        end_time='20231231'
    )

    # 获取成长因子
    growth = xtdata.get_factor_values(
        stock_list=stocks,
        factor_list=['revenue_growth', 'profit_growth'],
        start_time='20231231',
        end_time='20231231'
    )

    # 获取质量因子
    quality = xtdata.get_factor_values(
        stock_list=stocks,
        factor_list=['roe', 'roa', 'gross_margin'],
        start_time='20231231',
        end_time='20231231'
    )

    print("因子数据获取完成")
    return valuation, growth, quality
```

## 常用因子列表

### 估值因子

| 因子 | 说明 |
|------|------|
| pe | 市盈率 |
| pb | 市净率 |
| ps | 市销率 |
| pcf | 市现率 |

### 成长因子

| 因子 | 说明 |
|------|------|
| revenue_growth | 营收增速 |
| profit_growth | 利润增速 |
| net_asset_growth | 净资产增速 |

### 质量因子

| 因子 | 说明 |
|------|------|
| roe | 净资产收益率 |
| roa | 总资产收益率 |
| gross_margin | 毛利率 |
| net_margin | 净利率 |

## 因子查询函数

```python
# 单时间点查询
data = xtdata.get_factor_values(
    stock_list=['000001.SZ'],
    factor_list=['pe', 'pb'],
    start_time='20231231',
    end_time='20231231'
)

# 时间区间查询
data = xtdata.get_factor_values(
    stock_list=['000001.SZ'],
    factor_list=['pe'],
    start_time='20230101',
    end_time='20231231'
)
```

## 注意事项

1. **数据延迟**：因子数据可能有延迟
2. **停牌处理**：停牌股票因子值可能为空
3. **历史数据**：需要下载对应的历史数据