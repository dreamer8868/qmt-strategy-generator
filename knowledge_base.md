# 迅投研知识库完整文档

## 目录

- [新手入门](#新手入门)
  - [#前言](#前言)
  - [#注册安装_投研端](#注册安装_投研端)
  - [#前言](#前言)
- [内置 Python 教程](#内置-python-教程)
  - [#Python环境相关](#python环境相关)
  - [#ContextInfo.paint - 在界面上画图](#contextinfopaint---在界面上画图)
  - [#ContextInfo 对象](#contextinfo-对象)
  - [#ext_data - 获取扩展数据](#ext_data---获取扩展数据)
  - [#交易下单函数](#交易下单函数)
  - [#一、概述](#一概述)
  - [#获取行情示例](#获取行情示例)
  - [#数据下载](#数据下载)
  - [#opType - 操作类型](#optype---操作类型)
  - [#实时主推函数](#实时主推函数)
  - [#数据类](#数据类)
  - [#新建策略](#新建策略)
  - [#函数命名规则](#函数命名规则)
  - [#安装路径的选择](#安装路径的选择)
- [原生 Python (XtQuant) 教程](#原生-python-(xtquant)-教程)
  - [#导入xtquant库时提示NO module named 'xtquant.IPythonAPiClient'](#导入xtquant库时提示no-module-named-xtquantipythonapiclient)
  - [#XtQuant 能提供哪些服务](#xtquant-能提供哪些服务)
  - [#XtQuant.Xttrade 交易模块](#xtquantxttrade-交易模块)
  - [download_xtquant.html](#download_xtquanthtml)
  - [#XtQuant.XtData 行情模块](#xtquantxtdata-行情模块)
  - [#行情示例](#行情示例)
- [数据字典](#数据字典)
  - [#获取期货合约信息](#获取期货合约信息)
  - [#获取股票概况](#获取股票概况)
  - [#数据浏览器使用教程](#数据浏览器使用教程)
  - [#获取行业概念数据](#获取行业概念数据)
  - [#可转债数据](#可转债数据)
  - [#获取基金数据](#获取基金数据)
  - [#因子数据下载](#因子数据下载)
  - [#关于迅投指数计算规则的说明](#关于迅投指数计算规则的说明)
  - [#获取期权数据](#获取期权数据)
- [其他与常见问题](#其他与常见问题)
  - [#概述](#概述)
  - [#聚宽用户引导文档](#聚宽用户引导文档)
  - [#Token 使用相关](#token-使用相关)
  - [#场景化示例](#场景化示例)
  - [#概述](#概述)

---

## 新手入门

### #前言

**来源**: [https://dict.thinktrader.net/freshman/rookie.html](https://dict.thinktrader.net/freshman/rookie.html)



##### #前言

在本教程中，我们将直奔主题，避免无关紧要的内容。我们的目标是确保您能够顺利完成QMT的初次安装和配置，并成功运行您的第一个策略。跟着教程的步骤走，我们会尽量确保在您首次使用过程中，减少遇到任何非预期问题的可能性。

教程将分为如下部分：

##### #一、注册申请

券商 QMT 与投研端的区别：

###### #券商 QMT 申请

券商 QMT 需要跟对应券商申请，每家券商有各自不同的要求，具体可参考：券商支持 QMT 的列表（含资金门槛)在新窗口打开

###### #投研端购买

登录注册投研网站在新窗口打开，购买对应投研产品即可。

需注意的是，微信登录用户，一定要绑定手机号，设置好密码，这是客户端登录的基础。

##### #二、下载安装

###### #下载

#### #券商 QMT 的下载地址

开通权限后，可向自己的券商客户经理咨询。

#### #投研端的下载地址

登录投研网站在新窗口打开后，在用户中心在新窗口打开可以看到下载中心，在这里付费用户可以下载到投研端正式版，非付费用户将看到试用版，而且存在一定差异，不影响核心功能体验。

###### #安装

提示

视频安装教程视频讲解在新窗口打开

在安装 QMT 软件时，请不要安装在C盘，以避免因权限问题导致的使用问题。

若是只能安装到C盘，请在启动时选择以管理员权限启动。

#### #权限问题可能导致（非必现）

#### #安装目录的几个关键文件夹

##### #bin. x64 主文件夹

{安装目录}\/bin.x64

右键点击客户端启动的快捷方式，点击打开文件所在的位置，可以进入bin.x64主文件夹，在这个文件有下载的 Python 库、软件启动程序。

##### #datadir 数据文件夹

{安装目录}/datadir

在安装目录，即bin.x64主文件夹的上一级文件夹，我们可以找到datadir数据文件夹，下载的数据文件都在这里。

##### #log 日志所在文件夹

{安装目录}/userdata/log

日志文件是最常用的，你要记住，出了问题，技术同事最快的方式就是通过日志给你进行检查。

##### #三、通信设置

###### #基础操作

行情主站与历史数据相关；

交易中心与全推数据有关，包括涨幅、全推数据等

右上角全推行情，设置为五档行情。

部分未升级的券商 QMT，因市场状态服务器未选择迅投相关服务器，会导致：

注意

以上问题的解决方案，务必选择带迅投字样的交易/行情服务器。

##### #四、登录

###### #基础操作

#### #券商QMT

#### #投研端

###### #账号密码

#### #券商 QMT

券商QMT，使用券商给你的账号密码

#### #投研端

投研端，使用注册投研网站的手机号和密码

以上情况都请退出，切换到行情+交易/登录，再重新登录。

##### #五、下载 Python 库

###### #基础操作

首次下载软件后的第一件事情，就是下载 Python 库，

注意，该 Python 库与您本地已经安装的没有任何关系，也不要将地址指向已经安装好的Python，并不能产生作用。

下载完成后，需要重启生效

请不要在盘中操作，会限速，下载速度较慢。

解决方案

##### #六、行情设置

###### #基础操作

解决方案

解决方案

VIP用户建议优先连接VIP站点，数据更全，带宽更充裕；非VIP用户选择自己延迟低的站点连接即可

###### #券商 QMT 修改 VIP 行情账号

请参考修改账号的教程在新窗口打开

##### #七、数据下载

提示

###### #基础操作

#### #手动下载历史数据

在软件界面上，点击右下角行情按钮，进入行情界面，点击标签进入对应功能。

我们以下载行情数据为例：

下载K线数据的步骤

#### #自动下载历史数据

自动下载历史数据的步骤：

#### #通过python下载历史数据

参考链接：download_history_data的使用方法在新窗口打开

解决方案

解决方案

解决方案

##### #八、策略指标

###### #基础操作

#### #新建策略

#### #导入策略

券商 QMT：1. 点击进入【模型研究】界面2. 右键 -> 选择本地. rzrk导入

投研端：1. 点击【行情】界面,选择模型2. 右键 -> 选择本地. rzrk导入

#### #策略在副图作为指标运行

在主图上双击策略 VBA策略可以直接输出图像

#### #策略指标选股

操作流程

在行情界面双击【板块】打开股票列表界面，在股票列表界面【右键】打开选项菜单,选择【添加自定义指标】

在弹窗中选择要添加的【策略文件】，【指标】，【周期】，【复权方式】，在左侧选择 【策略文件】后，需要在右侧选择具体的【指标】

提示

选股时的复权方式要与自己实际看盘时的复权方式一致

解决方案

VBA策略:

python策略:

##### #九、策略回测

参考视频教程内置python回测在新窗口打开

##### #十、策略实盘

###### #账号区分

所谓实盘，其实也分为两种：模拟仿真账户和真实资金账户。

模拟仿真账户：投研网站提供的账户，账户自动绑定到对应账号的投研端中，登录即可看到。登录投研网站在新窗口打开

真实资金账户：即券商提供给你的资金账户，存入真实资金的。该账号只能联系券商获取

###### #基础操作

#### #交易账号登录

操作流程如下图：

#### #策略交易运行

操作流程：

点击界面上的【模型交易】按钮，进入策略设置界面

在左侧策略文件列表中，选择要进行交易的【策略】

在弹窗中选择【主图代码】，【账号类型】，【账号】，【周期】，特别要说明的是，在实盘交易中，无论选择什么周期，策略都是以tick级进行运行，周期选项只影响非快速下单时的passorder调用

点击【运行模式】栏按钮，选择策略是否对账户进行操作，其中：

点击【操作】栏按钮，即可开始策略交易

解决方案

解决方案

##### #十一、查看日志

日志对于发现和解决应用程序中的故障和错误非常有帮助。通过记录关键步骤、变量值和异常信息，可以追踪代码执行路径，帮助定位问题所在，便于我们分析。

###### #基础操作

解决方案

##### #十二、VIP函数列表

###### #通过GMD系列获取的函数

提示

gmd系列VIP数据都是通过指定period,或stock_list参数进行获取；如无特殊说明，其他参数与gmd函数一致

| 函数功能 | 原生python | 内置python | 备注 |
| --- | --- | --- | --- |
| 获取股票历史涨跌停价格 | period="stoppricedata" | None | 获取该数据前需要先调用xtdata.download_history_data进行下载，period参数选择"stoppricedata" |
| 股票快照指标 | period="snapshotindex" | None | 获取时需要先通过subscribe_quote进行订阅 |
| ETF实时申赎 | period="etfstatistics" | None | 支持下载历史行情，订阅实时行情，period参数需指定为etfstatistics， |
| 获取股票资金流向数据 | period="transactioncount1d" 或者 "transactioncount1m" | period="transactioncount1d" 或者 "transactioncount1m" | 获取该数据前需要先调用xtdata.download_history_data进行下载，period参数选择""transactioncount1d" 或者 "transactioncount1m" |
| 订单流数据 | period = "orderflow1m"等 | period = "orderflow1m"等 | 获取历史数据前需要先用download_history_data下载历史数据，订单流数据仅提供orderflow1m周期数据下载，其他周期的订单流数据都是通过1m周期合成的，该数据支持订阅 |
| 问董秘文本数据 | period='interactiveqa' | period='interactiveqa' | 获取数据前需要先用download_history_data下载历史数据 |
| 北向资金流数据 | 品种需指定为 'FFFFFF.SGT' # 北向资金代码；period需指定为northfinancechange1m等 | 见其他VIP函数表 | 获取前需要进行下载，不支持订阅 |
| 行业指数数据 | stock_list指定为['xxxxxx.BKZS'] | stock_code指定为['xxxxxx.BKZS'] | 各行业指数代码参考客户端界面,如SW1农林牧渔为 '260000.BKZS' |
| 商品市场指数 | stock_list指定为['xxxxxx.BKZS'] | stock_code指定为['xxxxxx.BKZS'] | 各商品板块指数代码参考客户端界面,如商品市场指数为 '290000.BKZS' |
| 历史主力合约数据 | period = "historymaincontract" | 见下表 | 原生：获取该数据前，需要通过download_history_data接口下载数据，下载时period参数需指定为historymaincontract内置: 通过界面端数据管理 - 过期合约数据 - 过期合约列表 |
| 上期所/上期能源五档盘口 | period = "l2quote" | period = "l2quote" | 支持订阅 |
| 期货仓单 | period = 'warehousereceipt' | None | 获取数据前需要先用download_history_data下载历史数据,period = 'warehousereceipt' |
| 期货席位 | period='futureholderrank' | None | 获取数据前需要先用download_history_data下载历史数据,period='futureholderrank' |
| 现货价格 | stock_list=["xxxxxxxxxxx.spor"] | stock_code=["xxxxxxxxxxx.spor"] | 获取数据前需要先用download_history_data下载历史数据,标的范围选择现货指数板块 |
| 期货加权指数 | stock_list = ['xxJQ00.xx'] | stock_code=["xxJQ00.xx"] | 获取数据前需要先用download_history_data下载历史数据,标的范围选择加权品种，支持订阅 |
| 交易所公告 | period='announcement' | period='announcement' | 获取数据前需要先用download_history_data下载历史数据 |

###### #其他VIP数据

| 函数功能 | 原生python | 内置python | 备注 |
| --- | --- | --- | --- |
| 获取历史ST数据 | xtdata.get_his_st_data | ContextInfo.get_his_st_data | 获取前需要先进行下载 |
| 获取交易日历 | xtdata.get_trading_calendar | get_trading_calendar | 内置需要通过界面端 - 节假日数据 - 下载原生的需要调用xtdata.download_holiday_data()下载 |
| 历史主力合约数据 | 见上表 | C.get_main_contract | 原生：获取该数据前，需要通过download_history_data接口下载数据，下载时period参数需指定为historymaincontract内置: 通过界面端数据管理 - 过期合约数据 - 过期合约列表 |
| 北向资金流数据 | 通过gmd获取，见上表 | C.get_north_finance_change | 使用前需要进行下载，不支持订阅 |
| 沪深港通持股数据 | None | C.get_hkt_details | 获取前需要通过界面端 - 港股资金流向数据 - 下载 |
| ETF申赎清单 | xtdata.get_etf_info | get_etf_info | 原生: 使用前需要调用xtdata.download_etf_info()下载数据内置: 通过界面端数据管理 - etf申赎清单下载数据 |
| 可转债信息 | xtdata.get_cb_info | None | 获取前需要先用download_cb_data下载可转债信息 |



---

### #注册安装_投研端

**来源**: [https://dict.thinktrader.net/videos/touyan/ty_register_install.html](https://dict.thinktrader.net/videos/touyan/ty_register_install.html)



#### #注册安装_投研端



---

### #前言

**来源**: [https://dict.thinktrader.net/freshman/ty_rookie.html](https://dict.thinktrader.net/freshman/ty_rookie.html)



##### #前言

《迅投研新手指南》教程从权限开通、安装登录、获取数据、添加指标、策略回测、实盘交易和问题处理等多个方面介绍了投研平台，旨在帮助初入平台的用户从整体上熟悉使用。

##### #一、投研权限

###### #投研端购买

登录注册投研网站在新窗口打开，购买对应投研产品即可。付费后自动开通权限，在用户中心在新窗口打开可以看到下载中心，在这里付费用户可以下载到投研端正式版，版本之间存在一定差异，不影响核心功能体验。可根据自己的需求下载投研版本，先锋版是更多客户的选择，即第2个软件安装包。

稳定版（windows版本）：运行稳定可靠，功能更新较慢，适合追求稳定性的用户。

先锋版（windows版本）：包含最新功能，可能存在不稳定因素，适合喜欢尝鲜的用户。

##### #二、安装登录

###### #安装流程

提示

视频安装教程视频讲解在新窗口打开

注意事项：

若是只能安装到C盘，请在启动时选择以管理员权限启动。

软件启动程序位置：

{安装目录}\/bin.x64

右键点击客户端启动的快捷方式，点击打开文件所在的位置，可以进入bin.x64主文件夹，在这个文件有下载的 Python 库、软件启动程序。

###### #登录流程

###### #添加账号

##### #三、下载 Python 库

###### #基础操作

首次下载软件后的第一件事情，就是下载 Python 库，

#### #Python库版本说明：

Py36普通版：是通用的旧版python库，与券商版QMT-Python库一致。

Py36因子版（推荐）：在通用的旧版python库基础上，增加了因子数据等最新功能，是更多客户的选择。

注意：下过【因子版】再切换回【普通版】需要删除所有库。

注意，该 Python 库与您本地已经安装的没有任何关系，也不要将地址指向已经安装好的Python，并不能产生作用。

下载完成后，需要重启生效

请不要在盘中操作，会限速，下载速度较慢。

##### #四、行情设置

投研端支持多路行情连接，客户端会根据用户权限自动连接有对应数据的行情站点，以保证用户在使用的过程中的数据畅通

###### #行情站点选择

VIP站点（国内期货，证券类业务数据）

| 地点 | IP地址 | 端口 |
| --- | --- | --- |
| VIP迅投绍兴电信 | 115.231.218.73 | 55310 |
| VIP迅投绍兴电信 | 115.231.218.79 | 55310 |
| VIP迅投郑州联通 | 42.228.16.211 | 55300 |
| VIP迅投郑州联通 | 42.228.16.210 | 55300 |
| VIP迅投郑州电信 | 36.99.48.20 | 55300 |
| VIP迅投郑州电信 | 36.99.48.21 | 55300 |

Level 2 数据站点

| 地点 | IP地址 | 端口 |
| --- | --- | --- |
| VIP迅投绍兴电信 | 115.231.218.70 | 55300 |

外盘数据站点（美股，港股，美期）

| 地点 | IP地址 | 端口 |
| --- | --- | --- |
| VIP迅投郑州联通 | 42.228.16.211 | 55300 |
| VIP迅投郑州联通 | 42.228.16.210 | 55300 |
| VIP迅投郑州电信 | 36.99.48.20 | 55300 |
| VIP迅投郑州电信 | 36.99.48.21 | 55300 |

迅投特色因子数据

| 地点 | IP地址 | 端口 |
| --- | --- | --- |
| VIP迅投因子 | 110.40.59.4 | 55300 |

###### #基础操作

###### #添加和修改行情站点

如需新增行情站点，请按教程操作: -如何在QMT上增加和修改IP和端口？全方位教程在新窗口打开

##### #五、数据下载

提示

###### #基础操作

#### #手动下载历史数据

在软件界面上，点击右下角行情按钮，进入行情界面，点击标签进入对应功能。

我们以下载下载K线数据的步骤为例：

#### #设置自动下载历史数据的步骤

#### #通过python下载历史数据

参考链接：download_history_data的使用方法在新窗口打开

##### #六、添加指标

###### #基础操作

#### #导入策略

迅投研系统支持导入文件后缀为.rzrk的策略文件，.rzrk是迅投特有的策略文件加密格式，导入的策略会保留原有的策略密码，个性化设置，目录位置等，相比明文代码传输具有更强的保密性

操作流程如下：

#### #新建策略

#### #查找和运行指标 / 策略

方法一

方法二

#### #策略指标选股

操作流程

在行情界面双击【板块】打开股票列表界面，在股票列表界面【右键】打开选项菜单,选择【添加自定义指标】

在弹窗中选择要添加的【策略文件】，【指标】，【周期】，【复权方式】，在左侧选择 【策略文件】后，需要在右侧选择具体的【指标】。注意：选股时的复权方式要与自己实际看盘时的复权方式一致。

如需要【盘中实时选股】，需要在添加完【指标】后，右键指标名称，在选项框中选择【刷新设置】

在弹窗中点击勾选【自动刷新】按钮，如果指标名称变成【绿色】则表示设置成功

指标全市场选股示例：

##### #七、策略回测

投研端支持Python与VBA进行模型开发。我们推荐使用VBA框架进行策略搭建，回测，不仅简单直观，而且底层是 C++ 运行，可以充分发挥电脑性能，获得最快速度体验，实现多进程操作，运行与回测效率卓越。

VBA框架：兼容主流交易终端指标语言，投研端内置大量功能强大、简洁易用的函数，加速开发进程。

Python框架：灵活多变，支持第三方包导入，也可以在原生Python 中应用多种库，兼容主流量化平台回测框架，方便用户顺畅切换至投研端。

###### #单股策略回测

投研端提供了完整单股指标回测模板，用户可以在客户端中修改【单股模型】系列模板，完成多指标，多周期，任意复杂度的指标回测

###### #多股策略回测

投研端支持批量调用vba进行并行运算，提升策略运行速度，我们为投研端用户提供了完整的调度模板（Python）

###### #无码回测

如果你是没有代码基础的用户，可通过【可视化策略】，直接筛选好条件，自动生成代码。

【视频教程】可视化策略回测视频教程在新窗口打开

【文档教程】

任意指标快速回测交易，一键复制可视化编辑在新窗口打开

可视化编辑器（0代码策略交易）使用教程在新窗口打开

###### #Python回测

如果你是python用户，投研端支持内置python及原生python，可以参考下方用法：

#### #内置Python回测

专为迅投交易平台设计，提供了交易相关的API，如下单、查询持仓等。 与迅投的交易系统紧密集成，可以直接在交易平台上运行策略并进行实盘交易。

【视频教程】内置Python回测视频教程在新窗口打开

【文档教程】逐 K 线驱动（handlebar）示例在新窗口打开

#### #原生Python回测

通过标准Python语言实现，具有广泛的库和框架支持。 通常用于开发各种类型的应用程序，不特定于交易。 可以通过调用外部库或API与交易平台进行交互，但可能需要额外的配置和集成工作。

【视频教程】在本地Python环境进行策略回测（以VsCode为例）在新窗口打开

【文档教程】QMT策略也能用原生python回测，支持多进程，在你熟悉的Pycharm或Vscode里，方便debug在新窗口打开

##### #八、策略实盘

###### #账号设置

账号分类

模拟仿真账户：即投研网站提供的账户，使用虚拟资金进行交易。用于策略回测和模拟交易，无实际资金风险。

真实资金账户：即期货公司提供给你的资金账户，存入真实资金的。使用实际资金进行交易。涉及真实的盈亏，风险较高。

###### #策略实盘交易

投研端支持将客户端中编写的VBA指标应用于实盘交易，且支持全市场实时监控计算和下单

教程链接：调用VBA指标，全市场实时交易，tick级运算在新窗口打开

###### #Python策略实盘交易

#### #策略交易运行

操作流程：

点击界面上的【模型交易】按钮，进入策略设置界面

在左侧策略文件列表中，选择要进行交易的【策略】

在弹窗中选择【主图代码】，【账号类型】，【账号】，【周期】，特别要说明的是，在实盘交易中，无论选择什么周期，策略都是以tick级进行运行，周期选项只影响非快速下单时的passorder调用

点击【运行模式】栏按钮，选择策略是否对账户进行操作，其中：

点击【操作】栏按钮，即可开始策略交易

注意事项：如果策略在实盘模式下，调用下单后不下单

解决方案

模拟实盘示例：场景_如何用Python实时调用vba指标？（支持内置/原生Py，并行计算速度提升10-100倍)在新窗口打开

##### #九、问题处理

报错带有pandas相关的，多半是Python库的问题。

解决方案

板块列表界面无行情或数据不更新，一般是行情或交易中心连接失败

解决方案

数据管理界面显示【下载完成】后还是没有数据

解决方案

策略在主图无输出

解决方案

VBA策略:

python策略:

非常见问题可以把日志发给技术人员查询。日志对于发现和解决应用程序中的故障和错误非常有帮助。通过记录关键步骤、变量值和异常信息，可以追踪代码执行路径，帮助定位问题所在，便于我们分析。

解决方案：如何找到日志？

解决方案



---

## 内置 Python 教程

### #Python环境相关

**来源**: [https://dict.thinktrader.net/innerApi/question_answer.html](https://dict.thinktrader.net/innerApi/question_answer.html)



##### #Python环境相关

###### #安装第三方 Python 库报错

问题描述：

"ImportError:Forbidden:Moduleopenpyxl not in whitelist!"

问题解答：

该报错是由于券商后台开启了 Python 库白名单，若您使用的是券商提供的QMT终端，请联系您的所属券商开通对应 Python 库白名单权限即可。

###### #启动策略时pandas库报错

报错信息1 ：NameError: name 'pandas' is not defined

解答：

该报错是指当前环境下没有找到pandas库

解决方法

报错信息2 ：AttributeError: module 'pandas' has no attribute 'core'

解答：

该报错是由于在pandas导入中被强行中断导致的

解决方法

重启客户端

###### #对第三方库的支持

QMT Python API 提供基于Python 3.6规范的标准量化投资策略应用程序接口，本文档示例代码基于Python 3.6规范。我司主要通过以下两种方式对外提供：

###### #系统自带的 Python 环境

QMT系统的安装包默认自带Python运行环境。用户安装完迅投客户端后，默认可以直接使用Python。在这个打包的Python环境中，迅投除了提供标准的Python api带的库外，还集成了如下一些第三方库：

| 名称 | 说明 |
| --- | --- |
| NumPy | NumPy (Numeric Python) 提供了许多高级的数值编程工具，如：矩阵数据类型、矢量处理，以及精密的运算库。专为进行严格的数字处理而产生。 |
| Pandas | Python Data Analysis Library 或 Pandas 是基于 NumPy 的一种工具，该工具是为了解决数据分析任务而创建的。Pandas 纳入了大量库和一些标准的数据模型，提供了高效地操作大型数据集所需的工具。Pandas 提供了大量能使我们快速便捷地处理数据的函数和方法。 |
| Patsy | 一个线性模型分析和构建工具库。 |
| SciPy | SciPy 函数库在 NumPy 库的基础上增加了众多的数学、科学以及工程计算中常用的库函数。例如线性代数、常微分方程数值求解、信号处理、图像处理、稀疏矩阵等等。 |
| Statsmodels | Python 的统计建模和计量经济学工具包，包括一些描述统计、统计模型估计和推断。 |
| TA_Lib | 称作技术分析库，是一种广泛用在程序化交易中进行金融市场数据的技术分析的函数库。它提供了多种技术分析的函数，可以大大方便我们量化投资中编程工作，内容包括：多种指标，如 ADX, MACD, RSI, 布林轨道等；K 线形态识别，如黄昏之星，锤形线等等。 |

###### #第三方库导入指引

除迅投提供的标准Python api和集成的部分第三方库，用户也可自己在Python官网下载其他所需第三方库，使用方式如下：

（1）本地安装Python环境，下载python3.6，Python官网：https://www.python.org/downloads/release/python-360/

（2）安装位置：C:\Python36

​ 新增环境变量：我的电脑--属性--高级系统设置--高级--环境变量---path：C:\Python36;C:\Python36\Scripts

​

（3）Python环境检查

​ Win+R 打开运行,输入cmd

​ 检查Python变量

（4）安装第三方库

​ 安装前先确认客户端安装目录，根据个人电脑进行调整。

​ 安装时若遇到下面错误提示，请执行pip更新命令python -m pip install --upgrade pip

​ 安装三方库命令pip install openpyxl -t E:\QMT交易端20962\bin.x64\Lib\site-packages

（5）检查安装结果

​ 安装位置\bin.x64\Lib\site-packages检查安装库

##### #业务规则相关

###### #交易所委托数量规则

##### #策略运行相关

###### #在策略没有勾选终端启动后自动运行的情况下，策略自动启动运行

情况一

策略被运行于行情界面的副图上，随客户端启动被启动

解决方法

在右上角的页面布局中选择恢复默认布局，并重启客户端

情况二

交易日切换/行情断线重连时，所有挂着的模型会被重新运行，这是正常的

##### #策略回测相关

###### #QMT在回测时如何选择复权方式

解答

回测是为了更贴近历史数据，但实际中各类配股、增发的动作，会造成价格的异常波动，为了避免这样的波动对回测的影响，我们推荐用户在回测中使用等比前复权价，这样在回测过程中，无需考虑配股、增发带来的变化，始终以统一标准的价格进行买卖，方便的同时也能得到更贴合历史数据的回测收益和表现。

##### #交易相关

###### #系统对象 ContextInfo 逐 k 线保存的机制

机制说明

ContextInfo是由底层维护并传递给init、handlebar等系统函数的参数，同一个 bar（不是 bar 里面的 tick，下同）内ContextInfo本质上是同一个变量且对其进行的修改只会对本次handlebar调用的下文所起作用。handlebar里对ContextInfo做的修改在该 bar 结束后才会进行保存，也就是说，对ContextInfo做的修改会在下一个 bar 体现出来。

具体来说，ContextInfo不同于一般 python 对象，做了逐 k 线更新设计，盘中主图品种每个 Level 1 分笔到达会触发handlebar函数调用，但只有 k 线结束时最后一个分笔触发的handlebar调用，对ContextInfo的修改才有效。

每次handlebar函数调用前会对ContextInfo对象进行深拷贝, 下一次分笔行情到来时，如果新的分笔不是新 k 线 bar 第一个分笔，则判断上一个分笔不是k线最后分笔，ContextInfo对象被回退为之前深拷贝的那个。

ContextInfo对象逐k线更新机制设计的目的，是为了在盘中时模拟k线的效果，只在k线结束的分笔触发的handlebar函数运行时生效一次，丢弃所有其他分笔的修改。

影响

该机制有两个影响，一是在ContextInfo对象中存数据每次分笔到达时会被深拷贝，拖慢策略运行；二是ContextInfo适用于记录逐k线生效的交易信号（quickTrade参数传0），不适宜立刻下单的情况。

如不需要模拟k线效果，希望调用交易函数后立刻下单，quickTrade参数可以传2， 下单记录可以用普通的全局变量保存, 不能存在ContextInfo对象的属性里(实现可以参考实盘示例7-调整至目标持仓Demo)。

###### #快速交易参数 quickTrade

下单函数passorder有可选参数快速交易quickTrade， 默认为0。

###### #下单与回报相关

为保证以尽快的速度执行交易信号, qmt 客户端提供的交易接口是异步的, 以快速交易参数填2的passorder函数为例，调用后会立刻发出委托, 然后返回。不会等待委托回报, 也不会阻塞python线程的运行。

委托/成交/持仓/账号信息的更新, 是在客户端后台进行的, python策略中无法手动控制。python提供的取账号信息接口get_trade_detail_data， 与四种交易回调函数, 都是从客户端本地缓存中读取数据 / 触发调用，不是调用时查询柜台再返回。客户端本地缓存状态定期接收柜台推送刷新，有交易主推的柜台50ms一次，没有交易主推的柜台1-6秒一次。 不能认为get_trade_detail_data查到的状态是与柜台完全一致的, 比如卖出委托后立刻查询, 不会查到对应委托, 可用资金也不会变多。

实盘策略需要设计盘中保存/更新委托状态的机制。常见的做法是用全局变量字典保存委托状态, 给每一笔委托独立的投资备注作为字典的key，委托状态作为字典的value, 下单后默认设置为待报, 之后查到委托后更新状态。如果某品种股票存在待报状态委托, 暂停该品种后续报单, 防止发生超单的情况。(实现可以参考实盘示例7-调整至目标持仓Demo)

QMT 所有策略是在同一个线程中被调用的，任意一个策略阻塞线程(死循环 sleep 加锁等操作)会导致所有策略的执行被阻塞，所以不能在策略里写等待操作。如需要多线程 / 多进程的用法，可以使用极简模式配合 xtquant 库使用

###### #QMT 下单失败

检查是否是在模型交易界面，实盘模式运行的策略。模拟模式只显示策略信号，不发出委托。

如运行到交易函数，未看到策略信号，检查交易函数是否使用了快速下单参数(quickTrade)，默认为0，只会在k线结束发出委托，日线及以上周期等于全天不会委托。传1时，非历史bar上执行时（ContextInfo.is_last_bar()为True），只要策略模型中调用到就触发下单交易。传2，无论是否是历史bar，运行到交易函数时立刻发出委托。

如果希望盘中出现信号立即下单，建议传1，这种情况下会有策略信号闪烁的风险，需要自己处理；如果希望K线结束下单（信号不闪烁），建议传0，通常情况下不建议传2

提示

具体到场景：

##### #行情相关

###### #QMT 行情数据基础概念

QMT行情数据主要分为三种，包括本地数据，全推数据，订阅数据。

本地数据：指下载到本地的行情数据加密文件。包括历史数据，适合回测模式使用，对应python接口为get_market_data_ex(subscribe=False)在新窗口打开

全推数据：指客户端启动后, 自动接收，更新的全市场最新数据快照， 包括日线的开高低收,成交量成交额，与五档盘口（在行情界面选择了五档行情时可用五档 具体见行情常规问题3）。支持取全市场品种, 只有最新值，没有历史值，服务器对交易所下发的数据即时转发，打包增量部分发送给下游客户端。可以用get_full_tick一次性取出当前最新值，也可以用subscribe_whole_quote注册回调函数，每次处理增量的部分。 对应python接口为get_full_tick在新窗口打开，subscribe_whole_quote在新窗口打开

订阅：指向行情服务器订阅指定品种行情, 共有四种周期(分笔 1分钟 5分钟 日线)，可以订阅当日数据，当天以前的需要用down_history_data下. 订阅有最大数量限制(例如：假设最大数量限制为300个，则可以单独订阅日线300个，若同时订阅日线和五分钟 则各150个)，如需订阅超过定义上限，可以在页面右上角，选购行情vip服务。对应python接口为subscribe_quote在新窗口打开和get_market_data_ex(subscribe=True,)在新窗口打开其中，使用get_market_data或get_market_data_ex(subscribe=True,)时客户端会自动订阅传入的品种，不需要额外调用subscibe_quote,但这种方式订阅的品种没有订阅号，无法手动反订阅，只能通过停止策略释放可订阅数。

警告

如果超出订阅数量限制，则返回的行情数据会使用前值填充，出现重复值，非正确行情数据。

###### #QMT 行情调用函数对比说明

注意

gmd系列函数在init中运行时，只能读取到本地数据，不会取到最新行情数据，因子，不建议在init中调用使用gmd系列函数

警告

不再推荐使用!

set_universe,get_history_data,get_market_data是早期订阅股票池, 取订阅的行情数据接口. 因为set_universe订阅的品种没有订阅号 无法在策略中反订阅, 只能通过停止策略释放订阅数。

###### #全推接口和订阅接口的分笔行情没有5档行情，只有最新价

问题描述

get_full_tick,subscribe_while_quote函数中获取分笔行情没有5档行情，只有最新价。

解决办法

修改行情源对应的全推行情级别，见下图

或者

###### #行情中心和交易中心到底有啥区别？

行情中心控制单支订阅，例如subscribe_quote

交易中心影响全推数据，例如get_full_tick,subscribe_whole_quote

###### #passorder使用对手价下单报错/有误

问题描述

passorder参数prType填写14(对手价下单)时，委托价格有误，或信息提示对手价无效，无法下单!

解决办法

修改行情源对应的全推行情级别，见下图

或者

###### #为什么在handlebar中获取期货tick时，tick是3S一个而非0.5s一个？

这是由于handlebar函数是逐K线驱动在新窗口打开的，在实时行情中，handlebar会随着主图标的tick的更新被调用。

在这个问题场景中，主图的标的通常被设置为股票，而股票的tick通常是3s一个，这就导致handlebar函数3s才被调用一次

解决方法

使用定时器(run_time)在新窗口打开进行计算

使用订阅推送(subscribe)在新窗口打开,在回调函数中进行计算

如果需要在handlebar中进行期货策略编写，建议将主图设置为期货品种，来保证handlebar调用频率

###### #为什么在非交易时间段handlebar也会被调用

handlebar受行情数据推送驱动，在非交易时段，行情服务会做一系列准备工作，其中可能伴随着服务重启，在重启后为了保证数据齐全，客户端会重新订阅数据，这时服务会推送最新的数据，客户端会把推送的最新数据更新至缓存，并向上层策略推送更新，也就是触发handlebar执行

这个合并数据的驱动执行只会在最新一根bar而不会在历史范围，策略可以根据需要处理这次推送或直接根据交易时间跳过这个驱动，例如判断time小于09:15则直接return

###### #关于证券状态openint值的详细说明

沪市

| 时间段 | 状态 | 编码 |
| --- | --- | --- |
| 9:15 - 9:25 | 盘前集合竞价 | 12 |
| 9:25 - 14:57 | 盘中连续竞价 | 13 |
| 14:57 - 15:00 | 盘后集合竞价 | 18 |
| 15:00 | 收盘状态 | 15 |
| 15:05 - 15:30 | 盘后定价 | 22 |
| 15:30 | 盘后定价结束 | 23 |
| 上一状态后 | 收盘状态 | 15 |

深市

| 时间段 | 状态 | 编码 |
| --- | --- | --- |
| 9:15 - 9:25 | 盘前集合竞价 | 12 |
| 9:25 - 9:30 | 休市 | 14 |
| 9:30 - 11:30 | 盘中连续竞价 | 13 |
| 11:30 - 13:00 | 休市 | 14 |
| 13:00 - 14:57 | 盘中连续竞价 | 13 |
| 14:57 - 15:00 | 盘后集合竞价 | 18 |
| 15:00 | 发收盘状态 | 15 |
| 15:05 - 15:30 | 盘后定价 | 22 |
| 15:30 | 盘后定价结束 | 23 |
| 上一状态后 | 收盘状态 | 15 |

##### #静态数据问题

###### #报错：[系统]ERROR：******.**获取合约乘数和最小变动价位失败，跳过

点击右下角【行情】按钮，选择【智能下载】，数据选项下拉框勾选【过期合约列表】点击该面板右下角【开始】，待过期合约数据补充完毕后，即可正常获取过期合约数据。

##### #软件运行日志相关

###### #如何找到软件运行日志

Log文件通常在安装目录下的.\userdata\log文件夹中，在.\userdata\log文件夹中，你可能会看到一个或者多个 log 文件，通常以'.log'作为扩展名。这些文件将包含软件运行时的详细情况。

投研：{安装目录}\userdata\log

说明

XtClient_20210922.log - 客户端常规日志

XtClient_datasource_20210922.log - 行情数据日志

XtClient_Formula_20210922.log - 策略运行日志

XtClient_FormulaOutput.log - 策略输出日志

QMT：{安装目录}\userdata\log

说明

XtClient_20210922.log - 客户端常规日志

XtClient_Formula_20210922.log - 策略运行日志

XtClient_FormulaOutput.log - 策略输出日志

XtClient_PerformanceFile_20210922.log - 客户端流程节点日志

极简模式：{安装目录}\userdata_mini\log

说明

XtMiniQuote_20210917.log - 行情策略模块日志

XtMiniQmt_20210917.log - 客户端常规日志

XtMiniQmt_perform_20210917.log - 客户端流程节点日志



---

### #ContextInfo.paint - 在界面上画图

**来源**: [https://dict.thinktrader.net/innerApi/drawing_function.html](https://dict.thinktrader.net/innerApi/drawing_function.html)



##### #ContextInfo.paint - 在界面上画图

在界面上画图

调用方法：ContextInfo.paint(name, value, index, line_style, color = 'white', limit = '')

参数：

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| name | string | 需显示的指标名 |  |
| value | number | 需显示的数值 |  |
| index | number | 显示索引位置 | 填 -1 表示按主图索引显示 |
| line_style | number | 线型 | 0：曲线42：柱状线 |
| color | string | 颜色（不填默认为白色） | blue：蓝色brown：棕cyan：蓝绿green：绿magenta：品红red：红white：白yellow：黄 |
| limit | string | 画线控制 | 'noaxis'：不影响坐标画线'nodraw'：不画线 |

**返回：**无

示例：

```python
def init(ContextInfo):
    realtimetag = ContextInfo.get_bar_timetag(ContextInfo.barpos)
    value = ContextInfo.get_close_price('', '', realtimetag) 
    ContextInfo.paint('close', value, -1, 0, 'white','noaxis')

```

##### #ContextInfo.draw_text - 在图形上显示文字

在图形上显示数字调用方法：ContextInfo.draw_text(condition, position, text)

参数：

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| condition | bool | 条件 |  |
| Position | number | 文字显示的位置 |  |
| text | string | 文字 |  |

**返回值：**无

示例：

```python
def init(ContextInfo):
    ContextInfo.draw_text(1, 10, '文字')

```

##### #ContextInfo.draw_number - 在图形上显示数字

在图形上显示数字

调用方法：ContextInfo.draw_number(cond, height, number, precision)

参数：

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| cond | bool | 条件 |  |
| height | number | 显示文字的高度位置 |  |
| text | string | 显示的数字 |  |
| precision | number | 为小数显示位数 | 取值范围 0 - 7 |

**返回值：**无

示例：

```python
def init(ContextInfo):
    close = ContextInfo.get_market_data(['close'])   
    ContextInfo.draw_number(1 > 0, close, 66, 1)

```

##### #ContextInfo.draw_vertline - 在数字 1 和数字 2 之间绘垂直线

在数字1和数字2之间绘垂直线

调用方法：ContextInfo.draw_vertline(cond, number1, number2, color = '', limit = '')

参数：

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| cond | bool | 条件 |  |
| number1 | number | 数字1 |  |
| number2 | number | 数字2 |  |
| color | string | 颜色（不填默认为白色） | blue：蓝色brown：棕cyan：蓝绿green：绿magenta：品红red：红white：白yellow：黄 |
| limit | string | 画线控制 | 'noaxis'：不影响坐标画线'nodraw'：不画线 |

返回：无

示例：

```python
def init(ContextInfo):
    close = ContextInfo.get_market_data(['close'])
    open = ContextInfo.get_market_data(['open'])
    ContextInfo.draw_vertline(1 > 0, close, open, 'cyan')

```

##### #ContextInfo.draw_icon - 在图形上绘制小图标

在图形上绘制小图标

调用方法：ContextInfo.draw_icon(cond, height, type)

参数：

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| cond | bool | 条件 |  |
| height | number | 图标的位置 |  |
| text | number | 图标的类型 | 1：椭圆0：矩形 |

**返回值：**无

示例：

```python
def init(ContextInfo):
    close = ContextInfo.get_market_data(['close'])
    ContextInfo.draw_icon(1 > 0, close, 0)

```



---

### #ContextInfo 对象

**来源**: [https://dict.thinktrader.net/innerApi/system_function.html](https://dict.thinktrader.net/innerApi/system_function.html)



###### #ContextInfo 对象

ContextInfo 是策略运行环境对象，是 init, after_init, handlebar 等基本方法的入参，里面包括了终端自带的属性和方法。一般情况下不建议对ContextInfo添加自定义属性，ContextInfo会随着bar的切换而重置到上一根bar的结束状态，建议用自建的全局变量来存储。详细说明请看这里在新窗口打开

###### #init - 初始化函数

初始化函数，只在整个策略开始时调用运行到一次。用于初始订阅行情，订阅账号信息使用。init函数执行完成前部分接口无法使用，如交易日获取函数get_trading_dates。

系统函数 不可被手动调用

参数：

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| ContextInfo | object | 策略运行环境对象，可以用于存储自定义的全局变量 |

返回：无

示例：

```python
def init(ContextInfo):
    ContextInfo.initProfit = 0

```

在init函数中订阅行情示例：

```python
#coding:gbk

def init(C):
	#init函数入参为ContextInfo对象 定义时可以选择更简短的形参名 如C
	#在init函数中 可以进行 订阅行情的操作
    #如需在行情回调函数中下单 下单函数需要传入ContextInfo对象 可以通过在init中定义回调函数 来使用外层的ContextInfo
	def my_callback_function(data):
		#自定义行情回调函数 入参为指数据字典
		print(data)
	stock = '600000.SH'
	C.subscribe_quote(stock, period = '5m', callback = my_callback_function)
	#init函数执行完成后 
	print('init函数执行完成')

```

###### #after_init - 初始化后函数

后初始化函数，在初始化函数执行完成后被调用一次。可以用于放置一次性触发的下单，取数据操作代码。

系统会在init函数执行完后和执行handlebar之前调用after_init, 有些init里不支持的函数比如ContextInfo.get_trading_dates可以在after_init里调用。

系统函数 不可被手动调用

参数：

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| ContextInfo | object | 策略运行环境对象，可以用于存储自定义的全局变量 |

返回：无

示例：

```python
#coding:gbk
def init(ContextInfo):
    print('init')  


def after_init(ContextInfo):
    print('系统会在init函数执行完后和执行handlebar之前调用after_init')


def handlebar(ContextInfo):
    if ContextInfo.is_last_bar():
        print('handlebar')


```

after_init函数中立刻下单示例：

```python
#coding:gbk

def after_init(C):
	#after_init 函数 可以用于执行运行开始时 需要执行一次的代码 例如下一笔委托
	#account变量是模型交易界面 添加策略时选择的资金账号 不需要手动填写 交易模型需要在模型交易界面运行 才有效
	#快速交易参数(quickTrade )填2 passorder函数执行后立刻下单 不会等待k线走完再委托。 可以在after_init函数 run_time函数注册的回调函数里进行委托 
	msg = f"投资备注字符串 用来区分不同委托"
	passorder(23, 1101, account, '600000.SH', 5, -1, 100, '测试下单', 2, msg, C)

```

###### #handlebar - 行情事件函数

系统函数 不可被手动调用

释义：行情事件函数，每根 K 线运行一次；实时行情获取状态下，先每根历史 K 线运行一次，再在每个 tick 数据来后驱动运行一次

历史k线上，按时间顺序每根K线触发一次调用；盘中，每个新到达的TICK数据驱动运行一次。可以作为行情驱动的函数，实现指标计算，回测，实盘下单的效果。

参数：

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| ContextInfo | object | 策略运行环境对象，可以用于存储自定义的全局变量 |

返回：无

示例：

```python
def handlebar(ContextInfo):
    # 输出当前运行到的 K 线的位置
    print(ContextInfo.barpos)

```

###### #ContextInfo.schedule_run - 设置定时器

说明

原型:

```python
ContextInfo.schedule_run(
    func:Callable, # 回调函数，到达定时器预定时间时触发调用，参数为ContextInfo类型，无需返回值
    time_point:Union[dt.datetime,str], # 表示预定的第一次触发时间，如果设置定时器时已经过了预定时间，会立即执行func以及后续逻辑；当使用str类型时，格式为'yyyymmddHHMMSS'如'20231231235959'，需要满足转换dt.datetime.strptime('20231231235959','%Y%m%d%H%M%S')
    repeat_times:int=0, # 表示在预定时间触发后按interval间隔再触发多少次
    interval:datetime.timedelta=None, # 表示预定时间触发后的后续重复执行的时间间隔
    name:str='' # 定时器任务组名，可用于定时器分组，多次设置同名定时任务不会互相覆盖，会计入同一个任务组，按任务组名取消时会全部取消
    )

```

参数：

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| func | Callable | 回调函数，到达定时器预定时间时触发调用，参数为ContextInfo类型，无需返回值，定义示例如下：def on_timer(C:ContextInfo): pass |
| time_point | Union[datetime.datetime,str] | 表示预定的第一次触发时间，如果设置定时器时已经过了预定时间，会立即执行func以及后续逻辑；当使用str类型时，格式为'yyyymmddHHMMSS'如'20231231235959'，需要满足转换datetime.datetime.strptime('20231231235959','%Y%m%d%H%M%S') |
| repeat_times | int | 表示在预定时间触发后按interval间隔再触发多少次，传-1表示不限制次数 |
| interval | datetime.timedelta | 表示预定时间触发后的后续重复执行的时间间隔 |
| name | str | 定时器任务组名，可用于定时器分组，多次设置同名定时任务不会互相覆盖，会计入同一个任务组，按任务组名取消时会全部取消 |

回调函数参数：ContextInfo：策略模型全局对象

返回值：

int类型，表示本次调用后生成的定时任务号，可用于取消本次定时任务，全局唯一不重复

示例：

```python
import datetime as dt
def on_timer(C:ContextInfo):
    print('hello world')
def init(ContextInfo):
    tid=ContextInfo.schedule_run(on_timer,'20231231235959',-1,dt.timedelta(minutes=1),'my_timer')
def handlebar(ContextInfo):
    pass
#此例为自2023-12-31 23:59:59后每60s运行一次on_timer

```

###### #ContextInfo.cancel_schedule_run - 取消由schedule_run产生的定时任务

原型：

```python
ContextInfo.cancel_schedule_run(
    key:Union[seq:int,name:str] # 定时任务号或定时任务组名称
    )

```

参数：

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| key: | Union[seq:int,name:str] | 类型为int时，表示按任务号取消;类型为str时，表示按任务组取消，会取消组内所有定时任务 |

返回值：

bool类型，表示是否取消成功，即是否能按key找到目标定时任务

示例：

```python

ContextInfo.cancel_schedule_run('my_timer') #取消my_timer任务组所有定时任务
ContextInfo.cancel_schedule_run(1) #取消任务号为1的定时任务


```

###### #ContextInfo.run_time - 设置定时器

设置定时器函数，可以指定时间间隔，定时触发用户定义的回调函数。适用与在盘中，持续判断交易信号的模型。

用法：ContextInfo.run_time(funcName,period,startTime)定时触发指定的 funcName函数, funcName函数由用户定义, 入参为ContextInfo对象。

参数：

回调函数参数：ContextInfo：策略模型全局对象

示例：

```python
import time
def init(ContextInfo):
    ContextInfo.run_time("f","5nSecond","2019-10-14 13:20:00")
def f(ContextInfo):
    print('hello world')

#此例为自2019-10-14 13:20:00后每5s运行一次函数f

```

注意

###### #stop - 停止处理函数

系统函数 不可被手动调用

释义：PY策略模型关闭停止前运行到的函数，复杂策略模型，如中间有起线程可通过在该函数内实现停止线程操作。注意, 当前版本stop函数被调用时交易连接已断开, 不能在stop函数中做报单 / 撤单操作.

参数：

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| ContextInfo | object | 策略运行环境对象，可以用于存储自定义的全局变量 |

示例：

```python
def stop(ContextInfo):
    print( 'strategy is stop !')

```

###### #ContextInfo.is_last_bar - 是否为最后一根K线

用法：ContextInfo.is_last_bar()

释义：判定是否为最后一根 K 线

参数：无

返回：bool，返回值含义：True 是右侧最新k线 False不是最新k线

True：是

False：否

示例：

```python
def handlebar(ContextInfo):
    print(ContextInfo.is_last_bar())

```

```python
False
False
...
False
True

```

###### #ContextInfo.is_new_bar - 判定是否为新的 K 线

用法：ContextInfo.is_new_bar()

释义：某根 K 线的第一个 tick 数据到来时，判定该 K 线为新的 K 线，其后的tick不会认为是新的 K 线

参数：无

返回：bool，返回值含义：

True：是

False：否

示例：

```python
def handlebar(ContextInfo):
    print(ContextInfo.is_new_bar()) #历史k线每根都是新k线 盘中 每根新k线第一个分笔返回True 其他分笔返回False

```

```python
True
True
...
True
False

```

###### #ContextInfo.get_stock_name - 根据代码获取名称

注意

我们计划后续版本抛弃这个函数，不建议继续使用，可以用ContextInfo.get_instrument_detail("stockcode")["InstrumentName"]来实现同样功能

用法：ContextInfo.get_stock_name('stockcode')

释义：根据代码获取名称

参数：stockcode：股票代码，如'000001.SZ'，缺省值 ' ' 默认为当前图代码

返回：string（GBK编码）

示例：

```python
def handlebar(ContextInfo):
    print(ContextInfo.get_stock_name('000001.SZ'))

```

```python
平安银行

```

###### #ContextInfo.get_open_date - 根据代码返回对应股票的上市时间

用法：ContextInfo.get_open_date('stockcode')

释义：根据代码返回对应股票的上市时间

参数：stockcode：股票代码，如'000001.SZ'，缺省值 ' ' 默认为当前图代码

返回：number

示例：

```python
def init(ContextInfo):
    print(ContextInfo.get_open_date('000001.SZ'))

```

```python
19910403

```

###### #ContextInfo.set_output_index_property - 设定指标绘制的属性

用法：ContextInfo.set_output_index_property(index_name,draw_style=0,color='white',noaxis=False,nodraw=False,noshow=False)

释义：设定指标绘制的属性，会最终覆盖掉指标对应的属性字段

参数：

返回：无

示例：

```python
def init(ContextInfo):
    ContextInfo.set_output_index_property('单位净值', nodraw = True)#使回测指标'单位净值'不画线

```

###### #create_sector - 创建板块

用法：create_sector(parent_node,sector_name,overwrite)

释义：创建板块

参数：

返回：sector_name2：实际创建的板块名

示例：

```python
sector=create_sector('我的','新建板块',False)

```

```python
新建板块

```

###### #create_sector_folder - 创建板块目录节点

用法：create_sector_folder(parent_node,folder_name,overwrite)

释义：创建板块目录节点

参数：

返回：sector_name2：实际创建的节点名

示例：

```python
folder=create_sector_folder('我的','新建分类',False)

```

```python
新建分类

```

###### #get_sector_list - 获取板块目录信息

用法：get_sector_list(node)

释义：获取板块目录信息

参数：

返回：info_list：[[s1,s2,...],[f1,f2,...]]s为板块名，f为目录节点名，例如[['我的自选'],['新建分类1']]

示例：

```python
get_sector_list('我的')

```

```python
[['我的自选', '龙头', '卖出篮子', 'TMP', '震荡', '待分析'], []]

```

###### #reset_sector_stock_list - 设置板块成分股

用法：reset_sector_stock_list(sector,stock_list)

释义：设置板块成分股

参数：

返回：result：bool，操作成功为True，失败为False

示例：

```python
reset_sector_stock_list('我的自选',['000001.SZ','600000.SH'])

```

```python
True / False

```

###### #remove_stock_from_sector - 移除板块成分股

用法：remove_stock_from_sector(sector,stock_code)

释义：移除板块成分股

参数：

返回：result：bool，操作成功为True，失败为False

示例：

```python
remove_stock_from_sector('我的自选','000001.SZ')

```

```python
True / False

```

###### #add_stock_to_sector - 添加板块成分股

用法：add_stock_to_sector(sector,stock_code)

释义：添加板块成分股

参数：

返回：result：bool，操作成功为True，失败为False

示例：

```python
add_stock_to_sector('我的自选','000001.SZ')

```

```python
True / False

```



---

### #ext_data - 获取扩展数据

**来源**: [https://dict.thinktrader.net/innerApi/quote_function.html](https://dict.thinktrader.net/innerApi/quote_function.html)



##### #ext_data - 获取扩展数据

获取扩展数据

调用方法：ext_data(extdataname, stockcode, deviation, ContextInfo)

参数：

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| extdataname | string | 扩展数据名 |  |
| stockcode | string | 证券代码 | 形式如 '600000.SH' |
| deviation | number | K 线偏移 | 0：不偏移，N：向右偏移N，-N：向左偏移N |
| ContextInfo | pythonObj | Python 对象 | ython 对象，这里必须是 ContextInfo |

返回：number

** 示例：**

```python
#coding:gbk
def init(ContextInfo):
	print(ext_data('CR', '600000.SH', 0, ContextInfo))

```

##### #ext_data_rank - 获取引用的扩展数据的数值在所有品种中的排名

获取引用的扩展数据的数值在所有品种中的排名

调用方法：ext_data_rank(extdataname, stockcode, deviation, ContextInfo)

参数：

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| extdataname | string | 扩展数据名 |  |
| stockcode | string | 证券代码 | 形式如 '600000.SH' |
| deviation | number | K 线偏移 | 0：不偏移，N：向右偏移N，-N：向左偏移N |
| ContextInfo | pythonObj | Python 对象 | ython 对象，这里必须是 ContextInfo |

返回：number

** 示例：**

```python
#coding:gbk
def init(ContextInfo):
	print(ext_data_rank('mycci', '600000.SH', 0, ContextInfo))

```

##### #ext_data_rank_range - 获取引用的扩展数据的数值在指定时间区间内所有品种中的排名

获取引用的扩展数据的数值在指定时间区间内所有品种中的排名

** 调用方法： **ext_data_rank_range(extdataname, stockcode, begintime, endtime, ContextInfo)

参数：

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| extdataname | string | 扩展数据名 |  |
| stockcode | string | 证券代码 | 形式如 '600000.SH' |
| begintime | string | 区间的起始时间 | 格式为 '2016-08-02 12:12:30'（包括该时间点在内） |
| endtime | string | 区间的结束时间 | 格式为 '2017-08-02 12:12:30' （包括该时间点在内） |
| ContextInfo | pythonObj | Python对象 | Python 对象，这里必须是 ContextInfo |

返回：pythonDict

** 示例：**

```python
#coding:gbk
def init(ContextInfo):
	print(ext_data_rank_range('mycci', '600000.SH','2022-08-02 12:12:30', '2023-08-02 12:12:30', ContextInfo))

```

##### #ext_data_range - 获取扩展数据在指定时间区间内的值

获取扩展数据在指定时间区间内的值

调用方法：ext_data_range(extdataname, stockcode, begintime, endtime, ContextInfo)

参数：

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| extdataname | string | 扩展数据名 |  |
| stockcode | string | 证券代码 | 形式如 '600000.SH' |
| begintime | string | 区间的起始时间 | 格式为 '2016-08-02 12:12:30'（包括该时间点在内） |
| endtime | string | 区间的结束时间 | 格式为 '2017-08-02 12:12:30' （包括该时间点在内） |
| ContextInfo | pythonObj | Python对象 | Python 对象，这里必须是 ContextInfo |

返回：pythonDict

示例：

```python
#coding:gbk
def init(ContextInfo):
	print(ext_data_range('mycci', '600000.SH','2022-08-02 12:12:30', '2023-08-02 12:12:30', ContextInfo))

```

##### #get_factor_value - 获取因子数据

获取因子数据

调用方法：get_factor_value(factorname, stockcode, deviation, ContextInfo)

参数：

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| factorname | string | 因子名称 |  |
| stockcode | string | 证券代码 | 形式如 '600000.SH' |
| deviation | number | K 线偏移 | 0 不偏移，N 向右偏移 N，-N 向左偏移 N |
| ContextInfo | pythonObj | Python对象 | Python 对象，这里必须是 ContextInfo |

返回：number

示例：

```python
#coding:gbk
def init(ContextInfo):
	print(get_factor_value('zzz', '600000.SH', 0, ContextInfo))

```

##### #get_factor_rank - 获取引用的因子数据的数值在所有品种中排名

获取引用的因子数据的数值在所有品种中排名

调用方法：get_factor_rank(factorname, stockcode, deviation, ContextInfo)

参数：

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| factorname | string | 因子名称 |  |
| stockcode | string | 证券代码 | 形式如 '600000.SH' |
| deviation | number | K 线偏移 | 0 不偏移，N 向右偏移 N，-N 向左偏移 N |
| ContextInfo | pythonObj | Python对象 | Python 对象，这里必须是 ContextInfo |

示例：

```python
#coding:gbk
def init(ContextInfo):
	print(get_factor_rank('zzz', '600000.SH', 0, ContextInfo))

```

##### #（不推荐）call_vba - 获取引用的 VBA 模型运行的结果

更推荐函数：

获取引用的 VBA 模型运行的结果

提示

注意

调用方法：call_vba(factorname, stockcode,[period, dividend_type, barpos],ContextInfo)

参数：

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| factorname | string | 因子名称 |  |
| stockcode | string | 证券代码 | 形式如 '600000.SH' |
| period | string | K 线偏移 | 可缺省，默认为当前主图周期线型 |
| dividend_type | string | 复权方式 | 可缺省，默认当前图复权方式，具体可选值如下 |
| barpos | number | 对应 bar 下标 | 可缺省，默认当前主图调用到的 bar 的对应下标xtInfo |
| ContextInfo | pythonObj | Python 对象 | Python 对象，这里必须是 ContextInfo |

period 可选值：

'tick'：分笔线 '1d'：日线 '1m'：1分钟线 '3m'：3分钟线 '5m'：5分钟线 '15m'：15分钟线 '30m'：30分钟线 '1h'：小时线 '1w'：周线 '1mon'：月线 '1q'：季线 '1hy'：半年线 '1y'：年线

dividend_type 可选值：

'none'：不复权 'front'：向前复权 'back'：向后复权 'front_ratio'：等比向前复权 'back_ratio'：等比向后复权

返回：number

示例：

```python
#coding:gbk
def init(ContextInfo):
	print(call_vba('MA.ma1', '600036.SH', ContextInfo))

```

@ tab 返回值

```python
-1.0

```



---

### #交易下单函数

**来源**: [https://dict.thinktrader.net/innerApi/trading_function.html](https://dict.thinktrader.net/innerApi/trading_function.html)



##### #交易下单函数

###### #passorder - 综合下单函数

综合下单函数，用于股票、期货、期权等下单和新股、新债申购、融资融券等交易操作推荐使用

提示

调用方法：

```python
passorder(
    opType, orderType, accountid
    , orderCode, prType, price, volume
    , strategyName, quickTrade, userOrderId
    , ContextInfo
)
'''
passorder(
    2 #opType 操作号
    , 1101 #orderType 组合方式
    , '1000044' #accountid 资金账号
    , 'cu2403.SF' #orderCode 品种代码
    , 14 #prType 报价类型
    , 0.0 #price 价格
    , 2 #volume 下单量
    , '示例下单' #strategyName 策略名称
    , 1 #quickTrade 快速下单标记
    , '投资备注' #userOrderId 投资备注
    , C #ContextInfo 策略上下文
)
'''

```

```python
#coding:gbk

'''
#### 在策略交易界面运行时，account的值会被赋值为策略配置中的账号，编辑器界面运行时，需要手动赋值
#### 编译器界面里执行的下单函数不会产生实际委托
'''
account = "test"
def init(ContextInfo):
    pass
def handlebar(ContextInfo):
    if not ContextInfo.is_last_bar():
        return
    # 单股单账号期货最新价买入 10 手，快速下单参数设置为 1
    passorder(0, 1101, account, "rb2405.SF", 5, -1, 10, "示例", 1, "投资备注",ContextInfo)
    
    # 单股单账号期货指定价买入 10 手，快速下单参数设置为 1
    passorder(0, 1101, account,  "rb2405.SF", 11, 3000, 10, "示例", 1, "投资备注",ContextInfo)
    
    # 单股单账号股票最新价买入 100 股（1 手），快速下单参数设置为 1   
    passorder(23, 1101, account, "000001.SZ", 5, 0, 100, "示例", 1, "投资备注",ContextInfo)
    
    # 单股单账号股票指定价买入 100 股（1 手），快速下单参数设置为 1
    passorder(23, 1101, account, "000001.SZ", 11, 7, 100, "示例", 1, "投资备注",ContextInfo)



```

参数：

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| opType | int | 交易类型 | 可选买、买，期货开仓、平仓等可选值参考opType-操作类型在新窗口打开 |
| orderType | int | 下单方式 | 可选值参考orderType-下单方式在新窗口打开可选按股票数量买卖或按照金额等方式买卖一、期货不支持 1102 和 1202;二、对所有账号组的操作相当于对账号组里的每个账号做一样的操作，如passorder (23, 1202, 'testS', '000001. SZ', 5, -1, 50000, ContextInfo)，意思就是对账号组testS里的所有账号都以最新价开仓买入 50000 元市值的000001.SZ平安银行；passorder (60,1101,"test",'510050. SH', 5,-1,1, ContextInfo)意思就是账号test申购 1 个单位 (900000股)的华夏上证50ETF (只申购不买入成分股)。 |
| accountID | string | 资金账号 | 下单的账号ID（可多个）或账号组名或套利组名（一个篮子一个套利账号，如 accountID = '股票账户名, 期货账号'） |
| orderCode | string | 下单代码 | 1. 如果是单股或单期货、港股，则该参数填合约代码；2. 如果是组合交易, 则该参数填篮子名称，参考组合交易在新窗口打开；3. 如果是组合套利，则填一个篮子名和一个期货合约名（如orderCode = '篮子名, 期货合约名'），请参考组合套利交易在新窗口打开 |
| prType | int | 下单选价类型 | 可选值参考prType-下单选价类型在新窗口打开特别的对于套利，这个 prType 只对篮子起作用，期货的采用默认的方式） |
| price | float | 下单价格 | 一、单股下单时，prType是模型价/科创板盘后定价时price有效；其它情况无效；1.1 即单股时，prType参数为11，49时被使用。1.2prType参数不为11，49时也需填写，填写的内容可为-1，0，2，100等任意数字；二、组合下单时，是组合套利时，price 作套利比例有效，其它情况无效。 |
| volume | int | 下单数量（股 / 手 / 元 / %） | 根据 orderType 值最后一位确定 volume 的单位，可选值参考volume - 下单在新窗口打开 |
| strategyName | string | 自定义策略名 | 一、用来区分order委托和deal成交来自不同的策略。根据该策略名，get_trade_detail_data，get_last_order_id函数可以获取相应策略名对应的委托或成交集合。strategyName只对同账号本地客户端有效，即strategyName只对当前客户端下的单进行策略区分，且该策略区分只能当前客户端使用。 |
| quickTrade | int | 设定是否立即触发下单 | 可选值参考quicktrade - 快速下单在新窗口打开passorder是对最后一根K线完全走完后生成的模型信号在下一根K线的第一个tick数据来时触发下单交易；采用quickTrade参数设置为1时，非历史bar上执行时（ContextInfo.is_last_bar()为True），只要策略模型中调用到就触发下单交易。quickTrade参数设置为2时，不判断bar状态，只要策略模型中调用到就触发下单交易，历史bar上也能触发下单，请谨慎使用。 |
| userOrderId | string | 用户自设委托 ID | 如果传入该参数，则strategyName和quickTrade参数也填写。对应order委托对象和deal成交对象中的m_strRemark属性，通过get_trade_detail_data函数或委托主推函数order_callback和成交主推函数deal_callback可拿到这两个对象信息。 |
| ContextInfo | class | 系统参数 | 含有k线信息和接口的上下文对象 |

返回：

无

更多示例：

###### #algo_passorder - 算法下单（拆单）函数

用于按固定时间间隔和固定规则把目标交易数量拆分成多次下单的交易函数

调用用法：

```python
algo_passorder(opType,orderType,accountid,orderCode,prType,price,volume,[strategyName,quickTrade,userOrderId,userOrderParam],ContextInfo)`

```

提示

算法交易下单，此时使用交易面板-程序交易-函数交易-函数交易参数中设置的下单类型(普通交易,算法交易,随机量交易) 如果函数交易参数使用未修改的默认值,此函数和passorder函数一致， 设置了函数交易参数后，将会使用函数交易参数的超价等拆单参数，algo_passorder内的prType若赋值,则优先使用该参数，若algo_passorder内的prType=-1,将会使用userOrderParam内的opType，若userOrderParam未赋值，则使用界面上的函数交易参数的报价方式

参数：其他参数同passorder，详细解释可参考passorder的说明userOrderParamdict[str:value]是用户自定义交易参数,主要用于修改算法交易的参数 其中KeyValue定义如下

注：所有参数均为非必选

| Key | Value类型 | Value |
| --- | --- | --- |
| OrderType | int | 普通交易:0算法交易:1随机量交易:2 |
| PriceType | int | 报价方式:数值同passorde prType |
| MaxOrderCount | int | 最大下单次数 |
| SinglePriceRange | int | 波动区间是否单向:否:0，是:1 |
| PriceRangeType | int | 波动区间类型按比例:0,按数值1 |
| PriceRangeValue | float | 波动区间(按数值) |
| PriceRangeRate | float | 波动区间(按比例)[0-1] |
| SuperPriceType | int | 单笔超价类型:按比例:0按数值1 |
| SuperPriceRate | float | 单笔超价(按比例)[0-1] |
| SuperPriceValue | float | 单笔超价(按数值) |
| VolumeType | int | 单笔基准量类型卖1+2+3+4+5量:0卖1+2+3+4量:1...卖1量:4买1量:5...买1+2+3+4+5量:9目标量:10目标剩余量:11持仓数量:12 |
| VolumeRate | float | 单笔下单比率[0-1] |
| SingleNumMin | float | 单笔下单量最小值 |
| SingleNumMax | float | 单笔下单量最大值 |
| ValidTimeType | int | 有效时间类型:0:按持续时间1按时间区间，默认为0 |
| ValidTimeElapse | int | 有效持续时间,ValidTimeType设置为0时生效 |
| ValidTimeStart | int | 有效开始时间偏移,ValidTimeType设置为1时生效 |
| ValidTimeEnd | int | 有效结束时间偏移,ValidTimeType设置为1时生效 |
| UndealtEntrustRule | int | 未成委托处理数值同prType |
| PlaceOrderInterval | int | 下撤单时间间隔 |
| UseTrigger | int | 是否触价:否:0是:1 |
| TriggerType | int | 触价类型:最新价大于:1最新价小于:2 |
| TriggerPrice | float | 触价价格 |
| SuperPriceEnable | int | 超价启用笔数 |

返回无示例

```python
#coding:gbk
userparam = {
    "OrderType": 1,
    "MaxOrderCount": 20,
    "SuperPriceType": 1,
    "SuperPriceValue": 1.12}
accid = '918800000818'  #资金账号
algo_passorder(23,1101,accid,'000001.SZ',5,15,1000,'',1,'strReMark',userparam,ContextInfo)
#表示修改算法交易的最大委托次数为20,单笔下单基准类型为按价格类型超价,单笔超价1.12元,其他参数同函数交易参数中设置

```

###### #smart_algo_passorder - 智能算法（VWAP 等）函数

提示

用于使用主动算法或被动算法交易的函数如VWAP TWAP等

调用方法一：

```python
smart_algo_passorder(opType,orderType,accountid,orderCode,prType,price,volume,strageName,quickTrade,userOrderId,smartAlgoType,limitOverRate,minAmountPerOrder,[targetPriceLevel,startTime,endTime,limitControl],ContextInfo)

```

提示

可选参数可缺省

参数：其他参数同passorder，详细解释可参考passorder的说明在新窗口打开

| 参数名 | 类型 | 说明 | 提示 |
| --- | --- | --- | --- |
| prType | int | 可选值：11:限价（只对单股情况支持,对组合交易不支持）12:市价特别的对于套利：这个prType只对篮子起作用，期货的采用默认的方式 |  |
| smartAlgoType | str | 智能算法类型 [enum_constants#smartAlgoType智能算法类型在新窗口打开] |  |
| limitOverRate | int | 量比 数据范围0-100 | 网格算法无此项若在algoParam中填写量比，则填写范围0-1的小数。 |
| minAmountPerOrder | int | 智能算法最小委托金额，数据范围0-100000 |  |
| targetPriceLevel | int | 智能算法目标价格,可选值：1：己方盘口 12：己方盘口23：己方盘口34：己方盘口45：己方盘口56：最新价7：对方盘口 | 一、输入无效值则targetPriceLevel为1二、本项只针对冰山算法,其他算法可缺省。 |
| startTime | str | 智能算法开始时间 | 格式"HH:MM:SS"，如"10:30:00"。如果缺省值，则默认为"09:30:00" |
| endTime | str | 智能算法截止时间 | 格式"HH:MM:SS"，如"14:30:00"。如果缺省值，则默认为"15:30:00" |
| limitControl | int | 涨跌停控制 | 默认值为11：涨停不卖跌停不买0：无限制 |

返回无

示例：

```python
#coding:gbk


def init(ContextInfo):
    pass


def after_init(ContextInfo):
    # # 使用smart_algo_passorder 下单
    smart_algo_passorder(
        23,                # 买入
        1101,              # 表示volume的单位是股
        account,           # 资金账号
        '000001.SZ',
        12,                #  11限价，12市价
        0,                 # 限价时，价格填任意数量占位
        50000,             # 5000股
        '',
        2,                 # quickTrade
        '',
        'VWAP',
        25,                 # 量比25%
        0,                  # 智能算法最小委托金额
        1,                  # 智能算法目标价格 本项只针对冰山算法,其他算法可缺省。
        "10:25:00",         # 开始时间
        "14:50:00",         # 结束时间
        1,                  # 涨跌停控制 1为涨停不卖跌停不卖 0 为无限制
        ContextInfo
        )

```

调用方法二：当时用algoParam时，函数声明为：smart_algo_passorder(opType,orderType,accountid,orderCode,prType,modelprice,volume,strageName,quickTrade,userid,smartAlgoType,startTime,endTime,algoParam,ContextInfo)参数均不可缺省smartAlgoType,startTime,endTime含义同上，algoParam请使用下面的方法获取：

#### #获取algoParam具体字段

释义

获取智能算法参数配置信息

用法

```python
get_smart_algo_param(algoList)

```

参数

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| algoList | list | 需要查询参数配置信息的算法名称列表, 若传空则查询全部有权限的算法参数配置信息 |

返回

返回一个字典，键为算法名称，值为参数字典列表。

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| key | string | 参数名称key值,即smart_algo_order中algoList字典需要传的键值 |
| name | string | 参数名称 |
| dataType | string | 参数类型 |
| valueRange | string | 参数范围 |
| defaultValue | string | 参数默认值 |
| enumName | string | 参数枚举值的名称 |
| enumValue | string | 参数实际的枚举值 |
| unit | string | 参数的单位, 当单位为%时, 值要填写小数而非参数范围所示的百分数值 |
| valueRangeByName | string | 不同算法参数范围 |
| defaultValueByName | string | 不同算法参数默认值 |

示例

```python
#coding:gbk


def init(ContextInfo):
    pass

    # 方法2 使用algoParam 和smart_algo_passorder
    # 该方法部分旧版本客户端可能会不支持
    # algoParam
    # 先获取所有需要传入的参数
    #
    print(get_smart_algo_param(['VWAP']))
    '''
    输出：[2024-01-30 11:21:10][智能算法1][SH000300][日线] 
    {'VWAP': [
        {'key': 'm_dLimitOverRate', 'name': '量比比例', 'dataType': '浮点数', 'valueRange': '0.00-100.00', 'defaultValue': '20.00', 'enumName': '', 'enumValue': '', 'unit': '%', 'valueRangByName': '', 'defaultValueByName': ''}, 
        {'key': 'm_dMinAmountPerOrder', 'name': '委托最小金额', 'dataType': '整数', 'valueRange': '0-100000', 'defaultValue': '0', 'enumName': '', 'enumValue': '', 'unit': '', 'valueRangByName': '', 'defaultValueByName': ''},
        {'key': 'm_dMaxAmountPerOrder', 'name': '委托最大金额', 'dataType': '浮点数', 'valueRange': '0.00-100000000.00', 'defaultValue': '0', 'enumName': '', 'enumValue': '', 'unit': '', 'valueRangByName': '', 'defaultValueByName': ''}, 
        {'key': 'm_nStopTradeForOwnHiLow', 'name': '涨跌停控制', 'dataType': '整数', 'valueRange': '', 'defaultValue': '涨停不卖跌停不买', 'enumName': '无,涨停不卖跌停不买', 'enumValue': '0,1', 'unit': '', 'valueRangByName': '', 'defaultValueByName': ''}, 
        {'key': 'm_dMulitAccountRate', 'name': '多账号总量比', 'dataType': '浮点数', 'valueRange': '0.00-100.00', 'defaultValue': '0', 'enumName': '', 'enumValue': '', 'unit': '%', 'valueRangByName': '', 'defaultValueByName': ''}, 
        {'key': 'm_strCmdRemark', 'name': '投资备注', 'dataType': '字符串', 'valueRange': '', 'defaultValue': '', 'enumName': '', 'enumValue': '', 'unit': '', 'valueRangByName': '', 'defaultValueByName': ''}]}
    '''
    algoParam={
    'm_dLimitOverRate': 0.25,      # 量比 25%
    'm_dMinAmountPerOrder':0,      # 委托最小金额
    'm_dMaxAmountPerOrder':10000,  # 委托最大金额
    'm_nStopTradeForOwnHiLow': 1,  # 涨跌停控制
    'm_dMulitAccountRate':0.30,    # 多账号总量比
    'm_strCmdRemark':  '投资备注1'  # 投资备注
    }
    smart_algo_passorder(
        23,
        1101,
        account,
        '600000.SH',
        12,
        0,
        10000,
        '',
        2,               # quickTrade
        '投资备注',
        'VWAP',
        "10:25:00",      # 开始时间
        "14:50:00",      # 结束时间
        algoParam,       # 算法参数
        ContextInfo
        ) 
    

```

###### #cancel-撤销委托

调用方法cancel(orderId, accountId, accountType, ContextInfo)

参数

| 参数名 | 类型 | 含义 | 说明 |
| --- | --- | --- | --- |
| orderId | string | 委托号 | 必填 |
| accountID | string | 资金账号 | 必填 |
| AccountType | string | 账号类型 可选：'FUTURE'：期货'STOCK'：股票'CREDIT'：信用'HUGANGTONG'：沪港通'SHENGANGTONG'：深港通'STOCK_OPTION'：期权 | 必填 |
| ContextInfo | class | 含有k线信息和接口的上下文对象 | 必填 |

返回bool，是否发出了取消委托信号，返回值含义：

True：是False：否

示例

```python
#coding:gbk
'''
（1）下单前,根据 get_trade_detail_data 函数返回账号的信息，判定资金是否充足，账号是否在登录状态，统计持仓情况等等。
（2）满足一定的模型条件，用 passorder 下单。
（3）下单后，时刻根据 get_last_order_id 函数获取委托和成交的最新id，注意如果委托生成了，就有了委托号（这个id需要自己保存做一个全局控制）。
（4）用该委托号根据 get_value_by_order_id 函数查看委托的状态，各种情况等。
当一个委托的状态变成“已成'后，那么对应的成交 deal 信息就有一条成交数据；用该委托号可查看成交情况。
*注：委托列表和成交列表中的委托号是一样的,都是这个 m_strOrderSysID 属性值。
可用 get_last_order_id 获取最新的 order 的委托号,然后根据这个委托号获取 deal 的信息，当获取成功后，也说明这笔交易是成了，可再根据 position 持仓信息再进一步验证。
（5）根据委托号获取委托信息，根据委托状态，或模型设定，用 cancel 取消委托。
'''


def init(ContextInfo):
    ContextInfo.accid = '6000000248'

def handlebar(ContextInfo):
    if ContextInfo.is_last_bar():
        orderid = get_last_order_id(ContextInfo.accid, 'stock', 'order')
        print(cancel(orderid, ContextInfo.accid, 'stock', ContextInfo))

```

```python
[2023-10-31 13:27:48][TESTC][SH000300][日线] True

```

###### #cancel_task - 撤销任务

调用方法cancel_task(taskId,accountId,accountType,ContextInfo)

参数

| 参数名 | 类型 | 含义 | 说明 |
| --- | --- | --- | --- |
| taskId | string | 委托号 | 必填 |
| accountID | string | 资金账号 | 必填 |
| AccountType | string | 账号类型 可选：'FUTURE'：期货'STOCK'：股票'CREDIT'：信用'HUGANGTONG'：沪港通'SHENGANGTONG'：深港通'STOCK_OPTION'：期权 | 必填 |
| ContextInfo | class | 含有k线信息和接口的上下文对象 | 必填 |

返回bool，是否发出了撤销任务信号，返回值含义：

True：是

False：否

示例

```python
#coding:gbk
'''
（1）根据get_trade_detail_data函数返回任务的信息,获取任务编号（m_nTaskId），任务状态等等；
（2）根据任务编号，用cancel_task取消委托。
'''

def init(ContextInfo):
    ContextInfo.accid = '6000000248'

def handlebar(ContextInfo):
    # 获取当前客户端所有的任务
    if ContextInfo.is_last_bar():
        objlist = get_trade_detail_data(ContextInfo.accid,'stock','task')
        for obj in objlist:
            cancel_task(str(obj.m_nTaskId),ContextInfo.accid,'stock',ContextInfo)

```

###### #pause_task - 暂停任务

暂停智能算法任务

调用方法pause_task(taskId,accountId,accountType,ContextInfo)

参数

| 参数名 | 类型 | 含义 | 说明 |
| --- | --- | --- | --- |
| taskId | string | 委托号 | 必填 |
| accountID | string | 资金账号 | 必填 |
| AccountType | string | 账号类型 可选：'FUTURE'：期货'STOCK'：股票'CREDIT'：信用'HUGANGTONG'：沪港通'SHENGANGTONG'：深港通'STOCK_OPTION'：期权 | 必填 |
| ContextInfo | class | 含有k线信息和接口的上下文对象 | 必填 |

返回bool，是否发出了暂停任务信号，返回值含义：

True：是

False：否

示例

```python
#coding:gbk
'''
（1）根据get_trade_detail_data函数返回任务的信息,获取任务编号（m_nTaskId），任务状态等等；
（2）根据任务编号，用pause_task暂停智能算法任务。
'''

def init(ContextInfo):
    ContextInfo.accid = '6000000248'    

def handlebar(ContextInfo):
    
    if ContextInfo.is_last_bar():
        # 获取当前客户端所有的任务
        objlist = get_trade_detail_data(ContextInfo.accid,'stock','task')
        for obj in objlist:
            pause_task(obj.m_nTaskId,ContextInfo.accid,'stock',ContextInfo)

```

###### #resume_task - 继续任务

继续智能算法任务

调用方法resume_task(taskId,accountId,accountType,ContextInfo)

参数

| 参数名 | 类型 | 含义 | 说明 |
| --- | --- | --- | --- |
| taskId | string | 委托号 | 必填 |
| accountID | string | 资金账号 | 必填 |
| AccountType | string | 账号类型 可选：'FUTURE'：期货'STOCK'：股票'CREDIT'：信用'HUGANGTONG'：沪港通'SHENGANGTONG'：深港通'STOCK_OPTION'：期权 | 必填 |
| ContextInfo | class | 含有k线信息和接口的上下文对象 | 必填 |

返回bool，是否发出了重启任务信号，返回值含义：

True：是

False：否

示例

```python
#coding:gbk
'''
（1）根据get_trade_detail_data函数返回任务的信息,获取任务编号（m_nTaskId），任务状态等等；
（2）根据任务编号，用resume_task启动已暂停智能算法任务。
'''

def init(ContextInfo):
    ContextInfo.accid = '6000000248'    
def handlebar(ContextInfo):
    if ContextInfo.is_last_bar():
        # 获取当前客户端所有的任务
        objlist = get_trade_detail_data(ContextInfo.accid,'stock','task')
        for obj in objlist:
            resume_task(obj.m_nTaskId,ContextInfo.accid,'stock',ContextInfo)

```

###### #get_basket-获取股票篮子

用法：get_basket(basketName)

释义：获取股票篮子

参数：

示例：

```python
print( get_basket('basket1') )

```

###### #set_basket-设置股票篮子

用法：set_basket(basketDict)

释义：设置passorder的股票篮子,仅用于passorder进行篮子交易,设置成功后,用get_basket可以取出后即可进行passorder组合交易下单

参数：

示例：

```python
table=[
    {'stock':'600000.SH','weight':0.11,'quantity':100,'optType':23},
    {'stock':'600028.SH','weight':0.11,'quantity':200,'optType':24},
]
basket={'name':'basket1','stocks':table}
set_basket(basket)
#一键买卖2份(2101代表用篮子里quantity字段)basket1里面的股票组合，即600000.SH买入200股，600028.SH卖出400股
passorder(35,2101,ContextInfo.accid,'basket1',5,-1,2,'basketOrder',2,'basketOrder',ContextInfo)

```

##### #交易查询函数

###### #get_trade_detail_data-查询账号资金信息、委托记录等

调用方法get_trade_detail_data(accountID, strAccountType, strDatatype, strategyName)或不区分策略get_trade_detail_data(accountID, strAccountType, strDatatype)

参数

| 参数名 | 类型 | 说明 | 备注 |
| --- | --- | --- | --- |
| accountID | string | 资金账号 | 必填 |
| strAccountType | string | 账号类型 可选：'FUTURE'：期货'STOCK'：股票'CREDIT'：信用'HUGANGTONG'：沪港通'SHENGANGTONG'：深港通'STOCK_OPTION'：期权 | 必填 |
| strDatatype | string | 要查询数据类型 可选：ACCOUNT：账号对象在新窗口打开或信用账号对象在新窗口打开POSITION：持仓在新窗口打开POSITION_STATISTICS：持仓统计在新窗口打开ORDER：委托在新窗口打开DEAL：成交在新窗口打开TASK：任务在新窗口打开 | 必填 |
| strategyName | string | 策略 当用passorder下单时指定了strategyName 参数时，当查询成交和委托时传入同样的strageName，则可以只返回包含strategyName的委托子集或成交子集 | strategyName参数只对成交和委托有效,选填 |

返回list，list 中放的是对应strDatatype的 Python对象，通过 dir(pythonobj) 可返回某个对象的属性列表。

有五种交易相关信息，包括：

ACCOUNT：账号对象在新窗口打开或信用账号对象在新窗口打开

POSITION：持仓明细在新窗口打开

POSITION_STATISTICS:持仓统计在新窗口打开

ORDER：委托在新窗口打开

DEAL：成交在新窗口打开

TASK：任务在新窗口打开

示例：

```python

#coding:gbk

account = '800174' # 在策略交易界面运行时，account的值会被赋值为策略配置中的账号，编辑器界面运行时，需要手动赋值；编译器环境里执行的下单函数不会产生实际委托

def init(ContextInfo):
    pass

def handlebar(ContextInfo):
    if not ContextInfo.is_last_bar():
        return
    
    orders = get_trade_detail_data(account, 'stock', 'order')
    print('查询委托结果：')
    for o in orders:
        print(f'股票代码: {o.m_strInstrumentID}, 市场类型: {o.m_strExchangeID}, 证券名称: {o.m_strInstrumentName}, 买卖方向: {o.m_nOffsetFlag}',
        f'委托数量: {o.m_nVolumeTotalOriginal}, 成交均价: {o.m_dTradedPrice}, 成交数量: {o.m_nVolumeTraded}, 成交金额:{o.m_dTradeAmount}')


    deals = get_trade_detail_data(account, 'stock', 'deal')
    print('查询成交结果：')
    for dt in deals:
        print(f'股票代码: {dt.m_strInstrumentID}, 市场类型: {dt.m_strExchangeID}, 证券名称: {dt.m_strInstrumentName}, 买卖方向: {dt.m_nOffsetFlag}', 
        f'成交价格: {dt.m_dPrice}, 成交数量: {dt.m_nVolume}, 成交金额: {dt.m_dTradeAmount}')

    positions = get_trade_detail_data(account, 'stock', 'position')
    print('查询持仓结果：')
    for dt in positions:
        print(f'股票代码: {dt.m_strInstrumentID}, 市场类型: {dt.m_strExchangeID}, 证券名称: {dt.m_strInstrumentName}, 持仓量: {dt.m_nVolume}, 可用数量: {dt.m_nCanUseVolume}',
        f'成本价: {dt.m_dOpenPrice:.2f}, 市值: {dt.m_dInstrumentValue:.2f}, 持仓成本: {dt.m_dPositionCost:.2f}, 盈亏: {dt.m_dPositionProfit:.2f}')


    accounts = get_trade_detail_data(account, 'stock', 'account')
    print('查询账号结果：')
    for dt in accounts:
        print(f'总资产: {dt.m_dBalance:.2f}, 净资产: {dt.m_dAssureAsset:.2f}, 总市值: {dt.m_dInstrumentValue:.2f}', 
        f'总负债: {dt.m_dTotalDebit:.2f}, 可用金额: {dt.m_dAvailable:.2f}, 盈亏: {dt.m_dPositionProfit:.2f}')
    
    position_statistics = get_trade_detail_data(account,"FUTURE",'POSITION_STATISTICS')
    for obj in position_statistics:
        if obj.m_nDirection == 49:
			continue
		PositionInfo_dict[obj.m_strInstrumentID+"."+obj.m_strExchangeID]={
		"持仓":obj.m_nPosition,
		"成本":obj.m_dPositionCost,
		"浮动盈亏":obj.m_dFloatProfit,
		"保证金占用":obj.m_dUsedMargin
		}
	print(PositionInfo_dict)

	

```

```python
8000000213
【2023-10-31 13:35:41.063】  [quote]start simulation mode
【2023-10-31 13:35:41.125】  查询委托结果：
股票代码: 000001, 市场类型: SZ, 证券名称: 平安银行, 买卖方向: 48 委托数量: 5000, 成交均价: 10.43, 成交数量: 2500, 成交金额:26075.0
查询成交结果：
股票代码: 000001, 市场类型: SZ, 证券名称: 平安银行, 买卖方向: 48 成交价格: 10.43, 成交数量: 2500, 成交金额: 26075.0
查询持仓结果：
股票代码: 110055, 市场类型: SH, 证券名称: 伊力转债, 持仓量: 10, 可用数量: 10 成本价: 174.66, 市值: 1767.50, 持仓成本: 1746.57, 盈亏: 20.93
股票代码: 000001, 市场类型: SZ, 证券名称: 平安银行, 持仓量: 2500, 可用数量: 0 成本价: 10.43, 市值: 26150.00, 持仓成本: 26075.00, 盈亏: 75.00
股票代码: 123018, 市场类型: SZ, 证券名称: 溢利转债, 持仓量: 10, 可用数量: 10 成本价: 353.02, 市值: 3117.42, 持仓成本: 3530.23, 盈亏: -412.81
股票代码: 128136, 市场类型: SZ, 证券名称: 立讯转债, 持仓量: 60, 可用数量: 60 成本价: 109.30, 市值: 6715.56, 持仓成本: 6558.03, 盈亏: 157.53
查询账号结果：总资产: 999999839.30, 净资产: 999999839.30, 总市值: 37750.48 总负债: 0.00, 可用金额: 999962089.17, 盈亏: -159.35
{'持仓': 22, '成本': 1726450.0, '浮动盈亏': 0.0, '保证金占用': 207174.0}

```

###### #get_history_trade_detail_data - 查询历史交易明细

用法：get_history_trade_detail_data(accountID,strAccountType,strDatatype,strStratDate,strEndDate);

释义：获取历史成交明细数据，返回结果为一个([timetag,obj...])的元组

参数：

accountID：string,账号； strAccountType：string,账号类型,有"FUTURE","STOCK","CREDIT","HUGANGTONG","SHENGANGTONG","STOCK_OPTION"； strDatatype：string,交易明细数据类型,有：持仓"POSITION"、委托"ORDER"、成交"DEAL"； strStratDate：string,开始时间,如'20240513'； strEndDate：string,结束时间,如'20240514'；

**返回：**list,list中放的是PythonObj,通过dir(pythonobj)可返回某个对象的属性列表示例：

```python
def handlebar(ContextInfo):
    obj_list = get_history_trade_detail_data('6000000248','stock','position','20240513','20240514')
    for time,data in obj_list:
        for obj in data:
            print(obj.m_strInstrumentID)
            print(dir(obj))#查看有哪些属性字段

```

###### #get_ipo_data-获取当日新股新债信息

用法：get_ipo_data([,type])

释义：获取当日新股新债信息，返回结果为一个字典,包括新股申购代码,申购名称,最大申购数量,最小申购数量等数据

参数：

示例：

```python
#coding:gbk
def init(ContextInfo):
    ipoData=get_ipo_data()# 返回新股新债信息
    ipoStock=get_ipo_data("STOCK")# 返回新股信息
    ipoCB=get_ipo_data("BOND")# 返回新债申购信息

```

###### #get_new_purchase_limit-获取账户新股申购额度

用法：get_new_purchase_limit(accid)

释义：获取账户新股申购额度，返回结果为一个字典,包括上海主板,深圳市场,上海科创版的申购额度

参数：

示例：

```python
def init(ContextInfo):
    ContextInfo.accid="10000001"# 返回新股新债信息
    purchase_limit=get_new_purchase_limit(ContextInfo.accid)

```

###### #get_value_by_order_id-根据委托号获取委托或成交信息

调用方法get_value_by_order_id(orderId, accountID, strAccountType, strDatatype)

参数

| 参数名 | 类型 | 含义 | 说明 |
| --- | --- | --- | --- |
| orderId | string | 委托号 | 必填 |
| accountID | string | 资金账号 | 必填 |
| strAccountType | string | 账号类型 可选：'FUTURE'：期货'STOCK'：股票'CREDIT'：信用'HUGANGTONG'：沪港通'SHENGANGTONG'：深港通'STOCK_OPTION'：期权 | 必填 |
| strDatatype | string | 要查询数据类型 可选：'ORDER'：委托'DEAL' ：成交 | 必填 |

返回

委托对象或成交对象

示例

```python
def init(ContextInfo):
    ContextInfo.accid = '6000000248'

def handlebar(ContextInfo):
    orderid = get_last_order_id(ContextInfo.accid, 'stock', 'order')
    print(orderid)
    obj = get_value_by_order_id(orderid,ContextInfo.accid, 'stock', 'order')
    print(obj.m_strInstrumentID)

```

```python

【2023-10-31 13:20:51.440】  [quote]start simulation mode
【2023-10-31 13:20:51.464】  719000001
000001

```

###### #get_last_order_id-获取最新的委托或成交的委托号

获取最新的委托或成交的委托号

提示

注意，下单后需要一段不确定的时间才能查询到此次委托的委托号，而且如果委托废单，则只能查询到上次成功下单的委托号

调用方法

```python
#### 区分策略，添加策略名称参数 strategyName
get_last_order_id(accountID, strAccountType, strDatatype, strategyName)

#### 不区分策略
get_last_order_id(accountID, strAccountType, strDatatype)

```

参数

| 参数名 | 类型 | 含义 | 说明 |
| --- | --- | --- | --- |
| accountID | string | 资金账号 | 必填 |
| strAccountType | string | 账号类型 可选：'FUTURE'：期货'STOCK'：股票'CREDIT'：信用'HUGANGTONG'：沪港通'SHENGANGTONG'：深港通'STOCK_OPTION'：期权 | 必填 |
| strDatatype | string | 要查询数据类型 可选：'ORDER'：委托'DEAL' ：成交 | 必填 |
| strategyName | string | 策略 当用passorder下单时指定了strategyName 参数时，当查询成交和委托时传入同样的strageName，则可以只返回包含strategyName的委托子集或成交子集 | 选填 |

返回

String，委托号，如果没找到返回 '-1'。

示例

```python
def init(ContextInfo):
    ContextInfo.accid = '6000000248'

def handlebar(ContextInfo):
    orderid = get_last_order_id(ContextInfo.accid, 'stock', 'order')
    print(orderid)
    obj = get_value_by_order_id(orderid,ContextInfo.accid, 'stock', 'order')
    print(obj.m_strInstrumentID)

```

###### #get_assure_contract-获取两融担保标的明细

用法：get_assure_contract(accId)

释义：获取信用账户担保合约明细

参数：

返回：list，list 中放的是StkSubjects在新窗口打开，通过 dir(pythonobj) 可返回某个对象的属性列表。

示例：

```python

def show_data(data):
    tdata = {}
    for ar in dir(data):
        if ar[:2] != 'm_':continue
        try:
            tdata[ar] = data.__getattribute__(ar)
        except:
            tdata[ar] = '<CanNotConvert>'
    return tdata

def handlebar(ContextInfo): 
    obj = get_assure_contract('6000000248')
    for i in obj[:3]:
		print(show_data(i))


"""
{'m_dAssureRatio': 0.0, # 担保品折算比例
'm_dFinRatio': 0.8, # 融资保证金比例
'm_dSloRatio': 1.0,  # 融券保证金比例
'm_eAssureStatus': 50,  # 是否可做担保
'm_eCreditFundCtl': 50, # 融资交易控制
'm_eCreditStkCtl': 50, # 融券交易控制
'm_eFinStatus': 48, # 融资状态
'm_eSloStatus': 48, # 融券状态
'm_nPlatformID': 10064,  # 平台号
'm_strAccountID': '95000857',  # 资金账号
'm_strBrokerID': '003', # 经纪公司编号
'm_strBrokerName': '光大证券信用',  # 证券公司
'm_strExchangeID': 'SH', # 交易所
'm_strInstrumentID':'510150' # 证券代码
"""
        

```

###### #get_enable_short_contract-获取可融券明细

提示

注:由于字段m_dSloRatio、m_dSloStatus提供来源和取担保品明细(get_assure_contract)重复，字段在2021年9月移除，后续用担保品明细接口获取,具体见担保标的对象字段说明在新窗口打开

用法：get_enable_short_contract(accId)

释义：获取信用账户当前可融券的明细

参数：

返回：list，list 中放的是CreditSloEnableAmount在新窗口打开，通过 dir(pythonobj) 可返回某个对象的属性列表。

示例：

```python

def show_data(data):
    tdata = {}
    for ar in dir(data):
        if ar[:2] != 'm_':continue
        try:
            tdata[ar] = data.__getattribute__(ar)
        except:
            tdata[ar] = '<CanNotConvert>'
    return tdata

def handlebar(ContextInfo):
    obj = get_enable_short_contract('6000000248')
    for i in obj[:3]:
		print(show_data(i))

"""
Rerutn:

{'m_eQuerySloType': 48, # 查询类型
'm_nEnableAmount': 0,  # 融券可融数量
'm_nPlatformID': 10064,  # 平台号
'm_strAccountID': '95000857',  # 资金账号
'm_strBrokerID': '003',  # 经纪公司编号
'm_strBrokerName': '光大证券信用',  # 证券公司
'm_strExchangeID': 'SH', # 标的市场
'm_strInstrumentID': '688321' # 证券代码
}

"""


```

###### #query_credit_account - 查询信用账户明细

注意

调用query_credit_account，该接口的查询结果将会推送给credit_account_callback，所以程序里需要按照函数参数实现函数credit_account_callback,callback返回的对象是CCreditAccountDetail在新窗口打开

用法：query_credit_account(accountId,seq,ContextInfo)释义：查询信用账户明细。本函数只能有一个查询，如果前面的查询正在进行中，后面的查询将会提前返回。

参数：

accountId：string，查询的两融账号

seq：int，查询序列号，建议输入唯一值以便对应结果回调

示例：

```python
#coding:gbk


import time

def init(ContextInfo):
	ContextInfo.accid='200133'
	
def handlebar(ContextInfo):
	if ContextInfo.is_last_bar():
		query_credit_account(ContextInfo.accid,int(time.time()),ContextInfo)
#### 该函数必须配合credit_account_callback回调才能使用
def credit_account_callback(ContextInfo,seq,result):
	print(seq)
	print(f":维持担保比例:{result.m_dPerAssurescaleValue:.2f},总负债:{result.m_dTotalDebt:.2f}")


```

```python
{'m_dAssureAsset': 0.0, 'm_dAssureEnbuyBalance': 0.0, 'm_dAvailable': 0.0, 'm_dBalance': 0.0, 'm_dEnableBailBalance': 0.0, 'm_dFinDealAvl': 0.0, 'm_dFinDebt': 0.0, 'm_dFinEnableQuota': 0.0, 'm_dFinFee': 0.0, 'm_dFinMaxQuota': 0.0, 'm_dFinUsedQuota': 0.0, 'm_dFundValue': 1.7976931348623157e+308, 'm_dMarketValue': 0.0, 'm_dOtherFare': 0.0, 'm_dPerAssurescaleValue': 9999.0, 'm_dSloDebt': 0.0, 'm_dSloEnableQuota': 0.0, 'm_dSloFee': 0.0, 'm_dSloMarketValue': 0.0, 'm_dSloMaxQuota': 0.0, 'm_dSloSellBalance': 0.0, 'm_dSloUsedQuota': 0.0, 'm_dStockValue': 1.7976931348623157e+308, 'm_dSurplusSloSellBalance': 0.0, 'm_dTotalDebt': 0.0, 'm_dUsedSloSellBalance': 0.0, 'm_strAccountID': '800000857'}


```

回调示例见query_credit_account在新窗口打开

###### #query_credit_opvolume - 查询两融最大可下单量

注意

调用query_credit_opvolume，该接口的查询结果将会推送给credit_opvolume_callback，所以必须配合credit_opvolume_callback回调才能使用

用法：query_credit_opvolume(accountId,stockCode,opType,prType,price,seq,ContextInfo)

释义：查询两融最大可下单量。

参数：

示例：

```python
#coding:gbk

import time

def init(ContextInfo):
	ContextInfo.accid='200133'
	
def handlebar(ContextInfo):
	if ContextInfo.is_last_bar():
        #查询accid账号担保品买入600000,SH限价10元的最大可下单量
		query_credit_opvolume(ContextInfo.accid,'600000.SH',33,11,10,int(time.time()),C) # 查询两融最大可下单量。
		time.sleep(0.5)
        #查询accid账号担保品买入600000,SH限价10元,000001.SZ担保品买入限价20元的最大可下单量
		query_credit_opvolume(ContextInfo.accid,["600000.SH","000001.SZ"],33,11,[10,20],int(time.time()),C) # 查询两融最大可下单量。

#### 该函数必须配合credit_opvolume_callback回调才能使用
def credit_opvolume_callback(ContextInfo,accid,seq,ret,result):
	print(seq)
	print(f'查询结果:{ret}') # 正常返回:1,正在查询中-1,输入账号非法:-2,输入查询参数非法:-3,超时等服务器返回报错:-4
	print(result)



```

```python
10
查询结果:1
{'000001.SZ': 0}


```

###### #get_option_subject_position-取期权标的持仓

用法：get_option_subject_position(accountID)

释义：取期权标的持仓

参数：

返回：list,list中放的是CLockPosition在新窗口打开,通过dir(pythonobj)可返回某个对象的属性列表

示例：

```python
data=get_option_subject_position('880399990383')
print(len(data));
forobjindata:
    print(obj.m_strInstrumentName,obj.m_lockVol,obj.m_coveredVol);

```

###### #get_comb_option-取期权组合持仓

用法：get_comb_option(accountID)

释义：取期权组合持仓

参数：

返回：list,list中放的是CStkOptCombPositionDetail在新窗口打开,通过dir(pythonobj)可返回某个对象的属性列表

示例：

```python
obj_list=get_comb_option('880399990383')
print(len(obj_list));
forobjinobj_list:
    print(obj.m_strCombCodeName,obj.m_strCombID,obj.m_nVolume,obj.m_nFrozenVolume)

```

###### #get_unclosed_compacts-获取未了结负债合约明细

用法：get_unclosed_compacts(accountID,accountType)

释义：获取未了结负债合约明细

参数：

返回：

list([ CStkUnclosedCompacts, ... ]) 负债列表，CStkUnclosedCompacts属性如下：

| 字段名称 | 类型 | 说明 |
| --- | --- | --- |
| m_strAccountID | string | 账号ID |
| m_nBrokerType | int | 账号类型1-期货账号2-股票账号3-信用账号5-期货期权账号6-股票期权账号7-沪港通账号11-深港通账号 |
| m_strExchangeID | string | 市场 |
| m_strInstrumentID | string | 证券代码 |
| m_eCompactType | int | 合约类型32-不限制48-融资49-融券 |
| m_eCashgroupProp | int | 头寸来源32-不限制48-普通头寸49-专项头寸 |
| m_nOpenDate | int | 开仓日期(如'20201231') |
| m_nBusinessVol | int | 合约证券数量 |
| m_nRealCompactVol | int | 未还合约数量 |
| m_nRetEndDate | int | 到期日(如'20201231') |
| m_dBusinessBalance | float | 合约金额 |
| m_dBusinessFare | float | 合约息费 |
| m_dRealCompactBalance | float | 未还合约金额 |
| m_dRealCompactFare | float | 未还合约息费 |
| m_dRepaidFare | float | 已还息费 |
| m_dRepaidBalance | float | 已还金额 |
| m_strCompactId | string | 合约编号 |
| m_strEntrustNo | string | 委托编号 |
| m_nRepayPriority | int | 偿还优先级 |
| m_strPositionStr | string | 定位串 |
| m_eCompactRenewalStatus | int | 合约展期状态48-可申请49-已申请50-审批通过51-审批不通过52-不可申请53-已执行54-已取消 |
| m_nDeferTimes | int | 展期次数 |

示例：

```python
get_unclosed_compacts('6000000248', 'CREDIT')

```

###### #get_closed_compacts-获取已了结负债合约明细

用法：get_closed_compacts(accountID,accountType)

释义：获取已了结负债合约明细

参数：

返回：

list([ CStkUnclosedCompacts, ... ]) 负债列表，CStkUnclosedCompacts属性如下：

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| m_strAccountID | string | 账号ID |
| m_nBrokerType | int | 账号类型1-期货账号2-股票账号3-信用账号5-期货期权账号6-股票期权账号7-沪港通账号11-深港通账号 |
| m_strExchangeID | string | 市场 |
| m_strInstrumentID | string | 证券代码 |
| m_eCompactType | int | 合约类型32-不限制48-融资49-融券 |
| m_eCashgroupProp | int | 头寸来源32-不限制48-普通头寸49-专项头寸 |
| m_nOpenDate | int | 开仓日期(如'20201231') |
| m_nBusinessVol | int | 合约证券数量 |
| m_nRetEndDate | int | 到期日(如'20201231') |
| m_nDateClear | int | 了结日期(如'20201231') |
| m_nEntrustVol | int | 委托数量 |
| m_dEntrustBalance | float | 委托金额 |
| m_dBusinessBalance | float | 合约金额 |
| m_dBusinessFare | float | 合约息费 |
| m_dRepaidFare | float | 已还息费 |
| m_dRepaidBalance | float | 已还金额 |
| m_strCompactId | string | 合约编号 |
| m_strEntrustNo | string | 委托编号 |
| m_strPositionStr | string | 定位串 |

示例：

```python
get_closed_compacts('6000000248', 'CREDIT')

```

##### #其他交易函数（仅回测可用）

警告

以下函数仅回测生效，实盘和模拟盘交易均不可用

###### #order_lots-指定手数交易

用法：order_lots(stockcode, lots[, style, price], ContextInfo[, accId])

释义：指定手数交易，指定手数发送买/卖单。如有需要落单类型当做一个参量传入，如果忽略掉落单类型，那么默认以最新价下单。

参数：

stockcode：代码，string，如 '000002.SZ'

lots：手数，int

style：下单选价类型，string，默认为最新价 'LATEST'，可选值：

'LATEST'：最新

'FIX'：指定 选此参数时必须指定有效的price参数，其他style值可不用传入price参数

'HANG'：挂单 用己方盘口挂单，即买入时用盘口买一价下单，卖出时用卖一价挂单，

'COMPETE'：对手

'MARKET'：市价

'SALE5', 'SALE4', 'SALE3', 'SALE2', 'SALE1'：卖5-1价

'BUY1', 'BUY2', 'BUY3', 'BUY4', 'BUY5'：买1-5价

price：价格，double

ContextInfo：PythonObj，Python 对象，这里必须是 ContextInfo

accId：账号，string

返回：无

示例：

```python
def handlebar(ContextInfo):
    # 按最新价下 1 手买入
    order_lots('000002.SZ', 1, ContextInfo, '600000248')

    # 用对手价下 1 手卖出
    order_lots('000002.SZ', -1, 'COMPETE', ContextInfo, '600000248')

    # 用指定价 37.5 下 2 手卖出
    order_lots('000002.SZ', -2, 'fix', 37.5, ContextInfo, '600000248')

```

###### #order_value-指定价值交易

用法：order_value(stockcode, value[, style, price], ContextInfo[, accId])

释义：指定价值交易，使用想要花费的金钱买入 / 卖出股票，而不是买入 / 卖出想要的股数，正数代表买入，负数代表卖出。股票的股数总是会被调整成对应的 100 的倍数（在中国 A 股市场 1 手是 100 股）。当您提交一个卖单时，该方法代表的意义是您希望通过卖出该股票套现的金额，如果金额超出了您所持有股票的价值，那么您将卖出所有股票。需要注意，如果资金不足，该 API 将不会创建发送订单。

参数：

stockcode：代码，string，如 '000002.SZ'

value：金额（元），double

style：下单选价类型，string，默认为最新价 'LATEST'，可选值：

'LATEST'：最新

'FIX'：指定

'HANG'：挂单

'COMPETE'：对手

'MARKET'：市价

'SALE5', 'SALE4', 'SALE3', 'SALE2', 'SALE1'：卖5-1价

'BUY1', 'BUY2', 'BUY3', 'BUY4', 'BUY5'：买1-5价

price：价格，double

ContextInfo：PythonObj，Python 对象，这里必须是 ContextInfo

accId：账号，string

返回：无

示例：

```python
def handlebar(ContextInfo):
    # 按最新价下 10000 元买入
    order_value('000002.SZ', 10000, ContextInfo, '600000248')

    # 用对手价下 10000 元卖出
    order_value('000002.SZ', -10000, 'COMPETE', ContextInfo, '600000248')

    # 用指定价 37.5 下 20000 元卖出
    order_value('000002.SZ', -20000, 'fix', 37.5, ContextInfo, '600000248')

```

###### #order_percent-指定比例交易

用法：order_percent(stockcode, percent[, style, price], ContextInfo[, accId])

释义：指定比例交易，发送一个等于目前投资组合价值（市场价值和目前现金的总和）一定百分比的买 / 卖单，正数代表买，负数代表卖。股票的股数总是会被调整成对应的一手的股票数的倍数（1 手是 100 股）。百分比是一个小数，并且小于或等于1（小于等于100%），0.5 表示的是 50%。需要注意，如果资金不足，该 API 将不会创建发送订单。

参数：

stockcode：代码，string，如 '000002.SZ'

percent：比例，double

style：下单选价类型，string，默认为最新价 'LATEST'，可选值：

'LATEST'：最新

'FIX'：指定

'HANG'：挂单

'COMPETE'：对手

'MARKET'：市价

'SALE5', 'SALE4', 'SALE3', 'SALE2', 'SALE1'：卖5-1价

'BUY1', 'BUY2', 'BUY3', 'BUY4', 'BUY5'：买1-5价

price：价格，double

ContextInfo：PythonObj，Python 对象，这里必须是 ContextInfo

accId：账号，string

返回：无

示例：

```python
def handlebar(ContextInfo):
    # 按最新价下 5.1% 价值买入
    order_percent('000002.SZ', 0.051, ContextInfo, '600000248')

    # 用对手价下 5.1% 价值卖出
    order_percent('000002.SZ', -0.051, 'COMPETE', ContextInfo, '600000248')

    # 用指定价 37.5 下 10.2% 价值卖出
    order_percent('000002.SZ', -0.102, 'fix', 37.5, ContextInfo, '600000248')

```

###### #order_target_value-指定目标价值交易

用法：order_target_value(stockcode, tar_value[, style, price], ContextInfo[, accId])

释义：指定目标价值交易，买入 / 卖出并且自动调整该证券的仓位到一个目标价值。如果还没有任何该证券的仓位，那么会买入全部目标价值的证券；如果已经有了该证券的仓位，则会买入 / 卖出调整该证券的现在仓位和目标仓位的价值差值的数目的证券。需要注意，如果资金不足，该API将不会创建发送订单。

参数：

stockcode：代码，string，如 '000002.SZ'

tar_value：目标金额（元），double，非负数

style：下单选价类型，string，默认为最新价 'LATEST'，可选值：

'LATEST'：最新

'FIX'：指定

'HANG'：挂单

'COMPETE'：对手

'MARKET'：市价

'SALE5', 'SALE4', 'SALE3', 'SALE2', 'SALE1'：卖5-1价

'BUY1', 'BUY2', 'BUY3', 'BUY4', 'BUY5'：买1-5价

price：价格，double

ContextInfo：PythonObj，Python 对象，这里必须是 ContextInfo

accId：账号，string

返回：无

示例：

```python
def handlebar(ContextInfo):
    # 按最新价下调仓到 10000 元持仓   
    order_target_value('000002.SZ', 10000, ContextInfo, '600000248')

    # 用对手价调仓到 10000 元持仓   
    order_target_value('000002.SZ', 10000, 'COMPETE', ContextInfo, '600000248')

    # 用指定价 37.5 下调仓到 20000 元持仓
    order_target_value('000002.SZ', 20000, 'fix', 37.5, ContextInfo, '600000248')

```

###### #order_target_percent-指定目标比例交易

用法：order_target_percent(stockcode, tar_percent[, style, price], ContextInfo[, accId])

释义：指定目标比例交易，买入 / 卖出证券以自动调整该证券的仓位到占有一个指定的投资组合的目标百分比。投资组合价值等于所有已有仓位的价值和剩余现金的总和。买 / 卖单会被下舍入一手股数（A 股是 100 的倍数）的倍数。目标百分比应该是一个小数，并且最大值应该小于等于1，比如 0.5 表示 50%，需要注意，如果资金不足，该API将不会创建发送订单。

参数：

stockcode：代码，string，如 '000002.SZ'

tar_percent：目标百分比 [0 ~ 1]，double

style：下单选价类型，string，默认为最新价 'LATEST'，可选值：

'LATEST'：最新

'FIX'：指定

'HANG'：挂单

'COMPETE'：对手

'MARKET'：市价

'SALE5', 'SALE4', 'SALE3', 'SALE2', 'SALE1'：卖5-1价

'BUY1', 'BUY2', 'BUY3', 'BUY4', 'BUY5'：买1-5价

price：价格，double

ContextInfo：PythonObj，Python 对象，这里必须是 ContextInfo

accId：账号，string

返回：无

示例：

```python
def handlebar(ContextInfo):
    # 按最新价下买入调仓到 5.1% 持仓
    order_target_percent('000002.SZ', 0.051, ContextInfo, '600000248')

    # 用对手价调仓到 5.1% 持仓   
    order_target_percent('000002.SZ', 0.051, 'COMPETE', ContextInfo, '600000248')

    # 用指定价 37.5 调仓到 10.2% 持仓
    order_target_percent('000002.SZ', 0.102, 'fix', 37.5, ContextInfo, '600000248')

```

###### #order_shares-指定股数交易

用法：order_shares(stockcode, shares[, style, price], ContextInfo[, accId])

释义：指定股数交易，指定股数的买 / 卖单,最常见的落单方式之一。如有需要落单类型当做一个参量传入，如果忽略掉落单类型，那么默认以最新价下单。

参数：

stockcode：代码，string，如 '000002.SZ'

shares：股数，int

style：下单选价类型，string，默认为最新价 'LATEST'，可选值：

'LATEST'：最新

'FIX'：指定

'HANG'：挂单

'COMPETE'：对手

'MARKET'：市价

'SALE5', 'SALE4', 'SALE3', 'SALE2', 'SALE1'：卖5-1价

'BUY1', 'BUY2', 'BUY3', 'BUY4', 'BUY5'：买1-5价

price：价格，double

ContextInfo：PythonObj，Python 对象，这里必须是 ContextInfo

accId：账号，string

返回：无

示例：

```python
def handlebar(ContextInfo):
    # 按最新价下 100 股买入 
    order_shares('000002.SZ', 100, ContextInfo, '600000248')

    # 用对手价下 100 股卖出   
    order_shares('000002.SZ', -100, 'COMPETE', ContextInfo, '600000248')

    # 用指定价 37.5 下 200 股卖出
    order_shares('000002.SZ', -200, 'fix', 37.5, ContextInfo, '600000248')

```

###### #buy_open-期货买入开仓

用法：buy_open(stockcode, amount[, style, price], ContextInfo[, accId])

释义：期货买入开仓

参数：

stockcode：代码，string，如 'IF1805.IF'

amount：手数，int

style：下单选价类型，string，默认为最新价 'LATEST'，可选值：

'LATEST'：最新

'FIX'：指定

'HANG'：挂单

'COMPETE'：对手

'MARKET'：市价

'SALE1'：卖一价

'BUY1'：买一价

price：价格，double

ContextInfo：PythonObj，Python 对象，这里必须是 ContextInfo

accId：账号，string

返回：无

示例：

```python
def handlebar(ContextInfo):
    # 按最新价 1 手买入开仓 
    buy_open('IF1805.IF', 1, ContextInfo, '110476')

    # 用对手价 1 手买入开仓   
    buy_open('IF1805.IF', 1, 'COMPETE', ContextInfo, '110476')

    # 用指定价 3750 元 2 手买入开仓
    buy_open('IF1805.IF', 2, 'fix', 3750, ContextInfo, '110476')

```

###### #buy_close_tdayfirst-期货买入平仓（平今优先）

用法：buy_close_tdayfirst(stockcode, amount[, style, price], ContextInfo[, accId])

释义：期货买入平仓，平今优先

参数：

stockcode：代码，string，如 'IF1805.IF'

amount：手数，int

style：下单选价类型，string，默认为最新价 'LATEST'，可选值：

'LATEST'：最新

'FIX'：指定

'HANG'：挂单

'COMPETE'：对手

'MARKET'：市价

'SALE1'：卖一价

'BUY1'：买一价

price：价格，double

ContextInfo：PythonObj，Python 对象，这里必须是 ContextInfo

accId：账号，string

返回：无

示例：

```python
def handlebar(ContextInfo):
    # 按最新价 1 手买入平仓，平今优先  
    buy_close_tdayfirst('IF1805.IF', 1, ContextInfo, '110476')

    # 用对手价 1 手买入平仓，平今优先   
    buy_close_tdayfirst('IF1805.IF', 1, 'COMPETE', ContextInfo, '110476')

    # 用指定价 3750 元 2 手买入平仓，平今优先
    buy_close_tdayfirst('IF1805.IF', 2, 'fix', 3750, ContextInfo, '110476')

```

###### #buy_close_ydayfirst-期货买入平仓（平昨优先）

用法：buy_close_ydayfirst(stockcode, amount[, style, price], ContextInfo[, accId])

释义：期货买入开仓，平昨优先

参数：

stockcode：代码，string，如 'IF1805.IF'

amount：手数，int

style：下单选价类型，string，默认为最新价 'LATEST'，可选值：

'LATEST'：最新

'FIX'：指定

'HANG'：挂单

'COMPETE'：对手

'MARKET'：市价

'SALE1'：卖一价

'BUY1'：买一价

price：价格，double

ContextInfo：PythonObj，Python 对象，这里必须是 ContextInfo

accId：账号，string

返回：无

示例：

```python
def handlebar(ContextInfo):
    # 按最新价 1 手买入平仓，平昨优先
    buy_close_ydayfirst('IF1805.IF', 1, ContextInfo, '110476')

    # 用对手价 1 手买入平仓，平昨优先   
    buy_close_ydayfirst('IF1805.IF', 1, 'COMPETE', ContextInfo, '110476')

    # 用指定价 3750 元 2 手买入平仓，平昨优先
    buy_close_ydayfirst('IF1805.IF', 2, 'fix', 3750, ContextInfo, '110476')

```

###### #sell_open-期货卖出开仓

用法：sell_open(stockcode, amount[, style, price], ContextInfo[, accId])

释义：期货卖出开仓

参数：

stockcode：代码，string，如 'IF1805.IF'

amount：手数，int

style：下单选价类型，string，默认为最新价 'LATEST'，可选值：

'LATEST'：最新

'FIX'：指定

'HANG'：挂单

'COMPETE'：对手

'MARKET'：市价

'SALE1'：卖一价

'BUY1'：买一价

price：价格，double

ContextInfo：PythonObj，Python 对象，这里必须是 ContextInfo

accId：账号，string

返回：无

示例：

```python
def handlebar(ContextInfo):
    # 按最新价 1 手卖出开仓
    sell_open('IF1805.IF', 1, ContextInfo, '110476')
    
    # 用对手价 1 手卖出开仓   
    sell_open('IF1805.IF', 1, 'COMPETE', ContextInfo, '110476')

    # 用指定价 3750 元 2 手卖出开仓
    sell_open('IF1805.IF', 2, 'fix',3750, ContextInfo, '110476')

```

###### #sell_close_tdayfirst-期货卖出平仓（平今优先）

用法：sell_close_tdayfirst(stockcode, amount[, style, price], ContextInfo[, accId])

释义：期货卖出平仓，平今优先

参数：

stockcode：代码，string，如 'IF1805.IF'

amount：手数，int

style：下单选价类型，string，默认为最新价 'LATEST'，可选值：

'LATEST'：最新

'FIX'：指定

'HANG'：挂单

'COMPETE'：对手

'MARKET'：市价

'SALE1'：卖一价

'BUY1'：买一价

price：价格，double

ContextInfo：PythonObj，Python 对象，这里必须是 ContextInfo

accId：账号，string

返回：无

示例：

```python
def handlebar(ContextInfo):
    # 按最新价下 1 手卖出平仓，平今优先
    sell_close_tdayfirst('IF1805.IF', 1, ContextInfo, '110476')
    
    # 用对手价 1 手卖出平仓，平今优先
    sell_close_tdayfirst('IF1805.IF', 1, 'COMPETE', ContextInfo, '110476')
    
    # 用指定价 3750 元 2 手卖出平仓，平今优先
    sell_close_tdayfirst('IF1805.IF', 1, 'fix', 3750, ContextInfo, '110476')

```

###### #sell_close_ydayfirst-期货卖出平仓（平昨优先）

用法：sell_close_ydayfirst(stockcode, amount[, style, price], ContextInfo[, accId])

释义：期货卖出平仓，平昨优先

参数：

stockcode：代码，string，如 'IF1805.IF'

amount：手数，int

style：下单选价类型，string，默认为最新价 'LATEST'，可选值：

'LATEST'：最新

'FIX'：指定

'HANG'：挂单

'COMPETE'：对手

'MARKET'：市价

'SALE1'：卖一价

'BUY1'：买一价

price：价格，double

ContextInfo：PythonObj，Python 对象，这里必须是 ContextInfo

accId：账号，string

返回：无

示例：

```python
def handlebar(ContextInfo): 
    # 按最新价 1 手卖出平仓，平昨优先 
    sell_close_ydayfirst('IF1805.IF', 1, ContextInfo, '110476')

    # 用对手价 1 手卖出平仓，平昨优先   
    sell_close_ydayfirst('IF1805.IF', 1, 'COMPETE', ContextInfo, '110476')

    # 用指定价 3750 元 2 手卖出平仓，平昨优先
    sell_close_ydayfirst('IF1805.IF', 2, 'fix', 3750, ContextInfo, '110476')

```

###### #[已弃用] get_debt_contract-获取两融负债合约明细

用法：get_debt_contract(accId)

释义：获取信用账户负债合约明细

此接口已弃用，替代接口为get_unclosed_compacts（获取未了结负债）和get_closed_compacts（获取已了结负债）

参数：

返回：list，list 中放的是PythonObj，通过 dir(pythonobj) 可返回某个对象的属性列表。

示例：

```python
def handlebar(ContextInfo):
    obj_list = get_debt_contract('6000000248')
    for obj in obj_list:
        # 输出负债合约名
        print(obj.m_strInstrumentName)

```

###### #get_hkt_exchange_rate-获取沪深港通汇率数据

用法：get_hkt_exchange_rate(accountID,accountType)

释义：获取沪深港通汇率数据

参数：

返回：

dict,字段释义：

bidReferenceRate:买入参考汇率

askReferenceRate:卖出参考汇率

dayBuyRiseRate:日间买入参考汇率浮动比例

daySaleRiseRate:日间卖出参考汇率浮动比例

示例：

```python
def init(ContextInfo):
      data=get_hkt_exchange_rate('6000000248','HUGANGTONG')
      print(data)

```



---

### #一、概述

**来源**: [https://dict.thinktrader.net/innerApi/start_now.html](https://dict.thinktrader.net/innerApi/start_now.html)



###### #一、概述

QMT 极速策略交易系统，以下简称QMT 系统，内置了3.6 版本的python运行环境，提供行情数据与交易下单两大核心功能。通过编写 python 脚本，可以完成指标计算，策略编写，策略回测，实盘下单等需求。

###### #二、场景需求

QMT 系统支持回测模型与实盘模型。

回测模型：指在历史 k 线上，自左向右逐根遍历 k 线，以模拟的资金账号记录每日的买卖信号，持仓盈亏，最终展示策略在历史上的净值走势结果。

实盘模型：指在盘中收取最新的动态行情，即时发送买卖信号到交易所，判断委托状态，需要实时重复报撤的模型。

两类模型分别有各自的注意点：

#### #回测模型

回测是遍历固定的历史数据：

回测模型取本地数据遍历，不需要向服务器订阅实时行情，应使用get_market_data_ex函数，指定subscribe参数为False，来读取本地行情数据。

回测模型的撮合规则为，指定交易价格在当前k线高低点间的，按指定价格撮合，超过高低点的，按当前 k 线收盘价撮合。委托数量大于可用数量时，按可用数量撮合。

#### #实盘模型

当你回测结束，你需要开始实盘模型，注意这里提到的实盘，指的是接收未来 K 线的数据，生成策略信号，进行交易下单。

提示

实盘模型也分模拟柜台模拟交易和真实柜台实盘交易两种。具体请参考如何配置账号在新窗口打开

你要运行实盘模型，QMT 系统提供两种交易模式：

默认的交易模式为逐 k 线生效(passorder函数快速交易quicktrade参数填0即默认值)，适用与需要在盘中模拟历史上逐 k 线的效果需求。例如选择一分钟周期，将下单判断，下单函数放在handlebar函数内，盘中主图每个分笔 (三秒一次)会触发一次handlebar函数调用，系统会暂存当前handlebar产生的下单信号。三秒后下一个分笔到达时，如果是新的一分钟 k 线的第一个分笔，判断上一个分笔为前一根k线最后分笔，会将暂存的交易信号发送给交易所，完成交易。如到达的下一个分笔不是新一根 k 线的，则判定当前 k 线未完成，丢弃暂存的交易信号。1 分钟 k 线情形，每根k线内会有 20 个分笔，前 19 个分笔产生的信号会被丢弃，最后一个分笔的信号，会在下一根k线，首个分笔到达时，延迟三秒发出。系统自带的ContxtInfo也做了同样的等待，回退处理，逐 k 线模式的交易记录可以保存在ContextInfo对象的属性中。详细说明参见常见问题：系统对象ContextInfo 逐K线保存的机制

QMT 系统也支持立即下单的交易模式，passorder函数的快速交易quicktrade参数填2，可以在运行后立刻发出委托，不对信号进行等待，丢弃的操作。此时需要用普通的全局变量(如自定义一个Class a())保存委托状态，不能存在ContextInfo的属性里。参见使用快速交易参数委托、调整至目标持仓Demo

实盘的撮合规则以交易所为准。股票品种的话，价格不能超过 2% 的价格笼子否则废单。数量超过可用数量时会废单。

实盘模型需要在模型交易界面执行。模型交易界面，选择新建策略交易，添加需要的模型。运行模式可以选择模拟或实盘。

提示

运行模式的模拟和实盘，与您使用的账号实际是实盘账号（真实交易所柜台）或是模拟账号（模拟交易柜台）无关。相关账号申请需要联系您做所在券商的工作人员，或者购买投研端账号在新窗口打开获取模拟柜台撮合服务。

###### #三、运行机制对比

QMT 系统提供两大类(事件驱动与定时任务)，共三种运行机制。

#### #逐 K 线驱动：handlebar

handlebar是主图历史 k 线+盘中订阅推送。运行开始时，所选周期历史 k 线从左向右每根触发一次handlebar函数调用。盘中时，主图品种每个新分笔数据到达，触发一次handlebar函数调用。

提示

盘中分笔驱动，但是逐 K 线生效。请参考常见问题：系统对象ContextInfo 逐K线保存的机制

#### #事件驱动 ：subscribe订阅推送

盘中订阅指定品种的分笔数据，新分笔到达时，触发指定的回调函数。

#### #定时任务 ：run_time定时运行

指定固定的时间间隔，持续触发指定的回调函数.

#### #不同机制匹配不同场景需求

| 机制 | 分类 | 特点 | 匹配需求 |
| --- | --- | --- | --- |
| 逐 K 线运行（handlebar） | 事件驱动 | 同时支持历史回测和盘中可模拟逐K线效果 | 在实盘中模拟逐K线运行的效果 |
| 订阅推送（subscribe） | 事件驱动 | 盘中行情分笔触发函数调用 | 盘中随分笔行情判断交易 |
| 定时运行（run_time） | 定时任务 | 固定间隔触发调用 | 盘中固定时间间隔判断交易 |

###### #四、逐 K 线驱动（handlebar）示例

因此，结合不同场景需求（回测或实盘），针对不同的机制（定时任务或事件驱动），我们分别给出回测与实盘的完整示例，复制到策略编辑器中即可使用。

在编写策略前，有以下注意事项：

警告

在编写一个策略时，首先需要在代码的最前一行写上：#coding:gbk统一脚本的编码格式是GBK

缩进需要统一 全部统一为····或者->

#### #回测示例-基于 handlebar

回测的操作流程请参考：界面操作-策略回测

复制代码以下代码到策略编辑器：

```python
#coding:gbk

#导入常用库
import pandas as pd
import numpy as np
import talib
#示例说明：本策略，通过计算快慢双均线，在金叉时买入，死叉时做卖出 点击回测运行 主图选择要交易的股票品种

def init(C):
	#init handlebar函数的入参是ContextInfo对象 可以缩写为C
	#设置测试标的为主图品种
	C.stock= C.stockcode + '.' +C.market
	#line1和line2分别为两条均线期数
	C.line1=10   #快线参数
	C.line2=20   #慢线参数
	#accountid为测试的ID 回测模式资金账号可以填任意字符串
	C.accountid = "testS"  

def handlebar(C):
	#当前k线日期
	bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')
	#回测不需要订阅最新行情使用本地数据速度更快 指定subscribe参数为否. 如果回测多个品种 需要先下载对应周期历史数据 
	local_data = C.get_market_data_ex(['close'], [C.stock], end_time = bar_date, period = C.period, count = max(C.line1, C.line2), subscribe = False)
	close_list = list(local_data[C.stock].iloc[:, 0])
	#将获取的历史数据转换为DataFrame格式方便计算
	#如果目前未持仓，同时快线穿过慢线，则买入8成仓位
	if len(close_list) <1:
		print(bar_date, '行情不足 跳过')
	line1_mean = round(np.mean(close_list[-C.line1:]), 2)
	line2_mean = round(np.mean(close_list[-C.line2:]), 2)
	print(f"{bar_date} 短均线{line1_mean} 长均线{line2_mean}")
	account = get_trade_detail_data('test', 'stock', 'account')
	account = account[0]
	available_cash = int(account.m_dAvailable)
	holdings = get_trade_detail_data('test', 'stock', 'position')
	holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID : i.m_nVolume for i in holdings}
	holding_vol = holdings[C.stock] if C.stock in holdings else 0
	if holding_vol == 0 and line1_mean > line2_mean:
		vol = int(available_cash / close_list[-1] / 100) * 100
		#下单开仓
		passorder(23, 1101, C.accountid, C.stock, 5, -1, vol, C)
		print(f"{bar_date} 开仓")
		C.draw_text(1, 1, '开')
	#如果目前持仓中，同时快线下穿慢线，则全部平仓
	elif holding_vol > 0 and line1_mean < line2_mean:
		#状态变更为未持仓
		C.holding=False
		#下单平仓
		passorder(24, 1101, C.accountid, C.stock, 5, -1, holding_vol, C)
		print(f"{bar_date} 平仓")
		C.draw_text(1, 1, '平')

```

基础信息设置请参考基础信息-字段描述

回测参数设置请参考回测参数-字段描述

#### #实盘示例-基于 handlebar

实盘的操作流程请参考：界面操作-模型交易

复制代码以下代码到策略编辑器：

```python
#coding:gbk

#### 导入包
import pandas as pd
import numpy as np
import datetime

"""
示例说明：双均线实盘策略，通过计算快慢双均线，在金叉时买入，死叉时做卖出
"""

class a():
	pass
A = a() #创建空的类的实例 用来保存委托状态 


def init(C):
	A.stock= C.stockcode + '.' + C.market #品种为模型交易界面选择品种
	A.acct= account #账号为模型交易界面选择账号
	A.acct_type= accountType #账号类型为模型交易界面选择账号
	A.amount = 10000 #单笔买入金额 触发买入信号后买入指定金额
	A.line1=17   #快线周期
	A.line2=27   #慢线周期
	A.waiting_list = [] #未查到委托列表 存在未查到委托情况暂停后续报单 防止超单
	A.buy_code = 23 if A.acct_type == 'STOCK' else 33 #买卖代码 区分股票 与 两融账号
	A.sell_code = 24 if A.acct_type == 'STOCK' else 34
	print(f'双均线实盘示例{A.stock} {A.acct} {A.acct_type} 单笔买入金额{A.amount}')

def handlebar(C):
	#跳过历史k线
	if not C.is_last_bar():
		return
	now = datetime.datetime.now()
	now_time = now.strftime('%H%M%S')
	# 跳过非交易时间
	if now_time < '093000' or now_time > "150000":
		return
	account = get_trade_detail_data(A.acct, A.acct_type, 'account')
	if len(account)==0:
		print(f'账号{A.acct} 未登录 请检查')
		return
	account = account[0]
	available_cash = int(account.m_dAvailable)
	#如果有未查到成交 查询成交
	if A.waiting_list:
		found_list = []
		deals = get_trade_detail_data(A.acct, A.acct_type, 'deal')
		for deal in deals:
			if deal.m_strRemark in A.waiting_list:
				found_list.append(deal.m_strRemark)
		A.waiting_list = [i for i in A.waiting_list if i not in found_list]
	if A.waiting_list:
		print(f"当前有未查到委托 {A.waiting_list} 暂停后续报单")
		return
	holdings = get_trade_detail_data(A.acct, A.acct_type, 'position')
	holdings = {i.m_strInstrumentID + '.' + i.m_strExchangeID : i.m_nCanUseVolume for i in holdings}
	#获取行情数据
	data = C.get_market_data_ex(["close"],[A.stock],period = '1d',count = max(A.line1, A.line2)+1)
	close_list = data[A.stock].values
	if len(close_list) < max(A.line1, A.line2)+1:
		print('行情长度不足(新上市或最近有停牌) 跳过运行')
		return
	pre_line1 = np.mean(close_list[-A.line1-1: -1])
	pre_line2 = np.mean(close_list[-A.line2-1: -1])
	current_line1 = np.mean(close_list[-A.line1:])
	current_line2 = np.mean(close_list[-A.line2:])
	#如果快线穿过慢线，则买入委托 当前无持仓 买入
	vol = int(A.amount / close_list[-1] / 100) * 100 #买入数量 向下取整到100的整数倍
	if A.amount < available_cash and vol >= 100 and A.stock not in holdings and pre_line1 < pre_line2 and current_line1 > current_line2:
		#下单开仓 ，参数说明可搜索PY交易函数 passorder
		msg = f"双均线实盘 {A.stock} 上穿均线 买入 {vol}股"
		passorder(A.buy_code, 1101, A.acct, A.stock, 14, -1, vol, '双均线实盘', 2 , msg, C)
		print(msg)
		A.waiting_list.append(msg)
	#如果快线下穿慢线，则卖出委托
	if A.stock in holdings and holdings[A.stock] > 0 and pre_line1 > pre_line2 and current_line1 < current_line2:
		msg = f"双均线实盘 {A.stock} 下穿均线 卖出 {holdings[A.stock]}股"
		passorder(A.sell_code, 1101, A.acct, A.stock, 14, -1, holdings[A.stock], '双均线实盘', 2 , msg, C)
		print(msg)
		A.waiting_list.append(msg)

```

警告

对于立刻下单的模型需要用普通的全局变量来保存状态不能ContextInfo对象存详细说明参考常见问题：系统对象ContextInfo 逐K线保存的机制

更多示例请参见完整示例

###### #五、事件驱动（subscribe）示例

#### #实盘示例-基于 subscribe

```python
#coding:gbk

class a():pass
A = a()
A.bought_list = []

account = 'testaccount'
def init(C):
	#下单函数的参数需要 ContextInfo对象 在init中定义行情回调函数 可以用到init函数的入参 不用手动传入 
	def callback_func(data):
		#print(data)
		for stock in data:
			current_price = data[stock]['close']
			pre_price = data[stock]['preClose']
			ratio = current_price / pre_price - 1
			print(stock, C.get_stock_name(stock), '当前涨幅', ratio)
			if ratio > 0 and stock not in A.bought_list:
				msg = f"当前涨幅 {ratio} 大于0 买入100股"
				print(msg)
				#下单函数passorder 安全起见处于注释状态 需要实际测试下单交易时再放开
				#passorder(23, 1101, account, stock, 5, -1, 100, '订阅下单示例', 2, msg, C)
				A.bought_list.append(stock)
	stock_list = ['600000.SH', '000001.SZ']
	for stock in stock_list:
		C.subscribe_quote(stock, period = '1d', callback = callback_func)

```

###### #六、定时任务（run_time）示例

#### #实盘示例-基于 run_time

```python
#coding:gbk
import time, datetime

class a():
	pass
A = a()

def init(C):
	A.hsa = C.get_stock_list_in_sector('沪深A股')
	A.vol_dict = {}
	for stock in A.hsa:
		A.vol_dict[stock] = C.get_last_volume(stock)
	A.bought_list = []
	C.run_time("f", "1nSecond", "2019-10-14 13:20:00")

def f(C):
	t0 = time.time()
	now = datetime.datetime.now()
	full_tick = C.get_full_tick(A.hsa)
	total_market_value = 0
	total_ratio = 0
	count = 0
	for stock in A.hsa:
		ratio = full_tick[stock]['lastPrice'] / full_tick[stock]['lastClose'] - 1
		if ratio > 0.09 and stock not in A.bought_list:
			msg = f"{now} {stock} {C.get_stock_name(stock)} 当前涨幅 {ratio} 大于5% 买入100股"
			#下单示例 安全起见处于注释状态 需要实际测试下单时可以放开 
			#passorder(23, 1101, account, stock, 5, -1, 100, '示例策略', 2, msg, C)
			A.bought_list.append(stock)
		market_value = full_tick[stock]['lastPrice'] * A.vol_dict[stock]
		total_ratio += ratio * market_value
		total_market_value += market_value
		count += 1
	total_ratio /= total_market_value
	total_ratio *= 100
	print(f'{now} 当前A股加权涨幅 {round(total_ratio, 2)}% 函数运行耗时{round(time.time()- t0, 5)}秒')

```



---

### #获取行情示例

**来源**: [https://dict.thinktrader.net/innerApi/code_examples.html](https://dict.thinktrader.net/innerApi/code_examples.html)



##### #获取行情示例

###### #按品种划分

#### #两融

##### #获取融资融券账户可融资买入标的

```python
#coding:gbk
def init(C):
	
	r = get_assure_contract('123456789')
	if len(r) == 0:
		print('未取到担保明细')
	else:
		finable = [o.m_strInstrumentID+'.'+o.m_strExchangeID for o in r if o.m_eFinStatus==48]
		print('可融资买入标的:', finable)


```

###### #按功能划分

#### #订阅K线全推

提示

订阅全市场1m周期K线

```python
#coding:gbk

import pandas as pd
import numpy as np

def init(C):
	stock_list = C.get_stock_list_in_sector("沪深A股")
	sub_num_dict = {i:C.subscribe_quote(
		stock_code = i, 
		period = '1m',  
		dividend_type = 'none',
		result_type = 'dict',  # 回调函数的行情数据格式
		callback = call_back  # 指定一个自定义的函数接收行情，自定义的函数只能有一个位置参数
		) for i in stock_list}

def call_back(data):
	print(data)


```

#### #获取N分钟周期K线数据

提示

```python
#coding:gbk

import pandas as pd
import numpy as np

def init(C):

	# start_date = '20231001'# 格式"YYYYMMDD"，开始下载的日期，date = ""时全量下载
	start_date = '20231001'# 格式"YYYYMMDD"，开始下载的日期，date = ""时增量下载
	end_date = "" # 格式同上，下载结束时间
	period = "3m" # 数据周期
	need_download = 1 # 取数据是空值时，将need_download赋值为1，确保正确下载了历史数据
	# code_list = ["110052.SH"] # 可转债
	# code_list = ["rb2401.SF", "FG403.ZF"] # 期货列表
	# code_list = ["HO2310-P-2500.IF"] # 期权列表
	code_list = ["000001.SZ", "600519.SH"] # 股票列表
	
	# 判断要不要下载数据
	if need_download:
		my_download(code_list, period, start_date, end_date)
	# 取数据
	data = C.get_market_data_ex([],code_list,period = period, start_time = start_date, end_time = end_date,dividend_type = "back_ratio")

	print(data)# 行情数据查看
	print(C.get_instrumentdetail(code_list[0])) # 合约信息查看
	
def hanldebar(C):
	return

def my_download(stock_list,period,start_date = '', end_date = ''):
	'''
	用于显示下载进度
	'''
	if "d" in period:
		period = "1d"
	elif "m" in period:
		if int(period[0]) < 5:
			period = "1m"
		else:
			period = "5m"
	elif "tick" == period:
		pass
	else:
		raise KeyboardInterrupt("周期传入错误")


	n = 1
	num = len(stock_list)
	for i in stock_list:
		print(f"当前正在下载{n}/{num}")
		
		download_history_data(i,period,start_date, end_date)
		n += 1
	print("下载任务结束")

```

#### #获取 Lv1 行情数据

本示例用于说明如何通过函数获取行情数据。

```python
#coding:gbk
#### get_market_data_ex(subscribe=True)有订阅股票数量限制
#### 即stock_list参数的数量不能超过500

#### get_market_data_ex(subscribe=False) 该模式下（非订阅模式），接口会从本地行情文件里获取数据，不会获取动态行情数，且不受订阅数限制，但需要提前下载数据
#### 下载数据在 操作/数据管理/补充数据选项卡里，按照页面提示下载数据

#### get_market_data_ex(subscribe=True) 该模式下（订阅模式），受订阅数量上限限制，可以取到动态行情

#### 建议每天盘后增量补充对应周期的行情

import time


def init(C):
	C.stock = C.stockcode + '.' + C.market
	# 获取指定时间的k线
	price = C.get_market_data_ex(['open','high','low','close'], [C.stock], start_time='', end_time='',period='1d', subscribe=False)
	print(price[C.stock].head())


def handlebar(C):

	bar_timetag = C.get_bar_timetag(C.barpos)
	bar_date = timetag_to_datetime(bar_timetag, '%Y%m%d%H%M%S')
	print('获取截至到%s为止前5根k线的开高低收等字段:'%(bar_date))
	# 获取截至今天为止前30根k线
	price = C.get_market_data_ex(
					[], [C.stock], 
					end_time=bar_date,
					period=C.period, 
					subscribe=True, 
					count=5,
					)
	print(price[C.stock].to_dict('dict'))


```

#### #获取 Lv2 数据（需要数据源支持）

##### #方法1 - 查询LV2数据

使用该函数后，会定期查询最新数据，并进行数据返回。

```python
#coding:gbk
def init(C):
	C.sub_nums  = []

	C.stock = C.stockcode+'.'+C.market
	for field in ['l2transaction', 'l2order', 'l2transactioncount', 'l2quote']:
		num = C.subscribe_quote(C.stock, period=field,
							dividend_type='follow',
							)
		
		C.sub_nums.append(num)

def handlebar(C):
	if not C.is_last_bar():
		return
	price = C.get_market_data_ex([],[C.stock],period='l2transaction',count=10)[C.stock]
	price_dict = price.to_dict('index')
	print(price_dict)
	for pos, t in enumerate(price_dict):
		print(f" 逐笔成交:{pos+1} 时间:{price_dict[t]['stime']}, 时间戳:{price_dict[t]['time']}, 成交价:{price_dict[t]['price']}, \
成交量:{price_dict[t]['volume']}, 成交额:{price_dict[t]['amount']} \
成交记录号:{price_dict[t]['tradeIndex']}, 买方委托号:{price_dict[t]['buyNo']},\
卖方委托号:{price_dict[t]['sellNo']}, 成交类型:{price_dict[t]['tradeType']}, \
成交标志:{price_dict[t]['tradeFlag']}, ")

	price = C.get_market_data_ex([],[C.stock],period='l2quote',count=10)[C.stock]
	price_dict = price.to_dict('index')
	print(price_dict)
	for pos, t in enumerate(price_dict):
		print(f" 十档快照:{pos+1} 时间:{price_dict[t]['stime']}, 时间戳:{price_dict[t]['time']}, 最新价:{price_dict[t]['lastPrice']}, \
开盘价:{price_dict[t]['open']}, 最高价:{price_dict[t]['high']} 最低价:{price_dict[t]['low']}, 成交额:{price_dict[t]['amount']},\
成交总量:{price_dict[t]['volume']}, 原始成交总量:{price_dict[t]['pvolume']}, 证券状态:{price_dict[t]['stockStatus']}, 持仓量:{price_dict[t]['openInt']},\
成交笔数:{price_dict[t]['transactionNum']},前收盘价:{price_dict[t]['lastClose']},多档委卖价:{price_dict[t]['askPrice']},多档委卖量:{price_dict[t]['askVol']},\
多档委买价:{price_dict[t]['bidPrice']},多档委买量:{price_dict[t]['bidVol']}")


	price = C.get_market_data_ex([],[C.stock],period='l2order',count=10)[C.stock]
	price_dict = price.to_dict('index')
	for pos, t in enumerate(price_dict):
		print(f" 逐笔委托:{pos+1} 时间:{price_dict[t]['stime']}, 时间戳:{price_dict[t]['time']}, 委托价:{price_dict[t]['price']}, \
委托量:{price_dict[t]['volume']}, 委托号:{price_dict[t]['entrustNo']} \
委托类型:{price_dict[t]['entrustType']}, 委托方向:{price_dict[t]['entrustDirection']},\
")
#### 委托类型: 0：未知 1: 买入,2: 卖出,3: 撤单


	price = C.get_market_data_ex([],[C.stock],period='l2transactioncount',count=10)[C.stock]
	price_dict = price.to_dict('index')
	for pos, t in enumerate(price_dict):
		print('大单统计:', price_dict[t])

def stop(C):
	for num in C.sub_nums:
		C.unsubscribe_quote(num)



```

```python
{'20240220150000.000': {'amount': 2946.0, 'buyNo': 33949158, 'price': 9.82, 'sellNo': 33860170, 'seq': 33952658, 'stime': '20240220150000.000', 'time': 1708412400000, 'tradeFlag': 1, 'tradeIndex': 33952658, 'tradeType': 0, 'volume': 300}}
 逐笔成交:1 时间:20240220150000.000, 时间戳:1708412400000, 成交价:9.82, 成交量:300, 成交额:2946.0 成交记录号:33952658, 买方委托号:33949158,卖方委托号:33860170, 成交类型:0, 成交标志:1, 
{'20240220145839.000': {'amount': 1080809029.2600002, 'askPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'askVol': [12462, 666, 0, 0, 0, 0, 0, 0, 0, 0], 'bidPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'bidVol': [12462, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'high': 9.84, 'lastClose': 9.81, 'lastPrice': 9.82, 'lastSettlementPrice': 0.0, 'low': 9.73, 'open': 9.790000000000001, 'openInt': 18, 'pvolume': 110505198, 'settlementPrice': 0.0, 'stime': '20240220145839.000', 'stockStatus': 8, 'time': 1708412319000, 'transactionNum': 52246, 'volume': 1105052}, '20240220145848.000': {'amount': 1080809029.2600002, 'askPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'askVol': [12587, 586, 0, 0, 0, 0, 0, 0, 0, 0], 'bidPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'bidVol': [12587, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'high': 9.84, 'lastClose': 9.81, 'lastPrice': 9.82, 'lastSettlementPrice': 0.0, 'low': 9.73, 'open': 9.790000000000001, 'openInt': 18, 'pvolume': 110505198, 'settlementPrice': 0.0, 'stime': '20240220145848.000', 'stockStatus': 8, 'time': 1708412328000, 'transactionNum': 52246, 'volume': 1105052}, '20240220145857.000': {'amount': 1080809029.2600002, 'askPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'askVol': [13735, 2880, 0, 0, 0, 0, 0, 0, 0, 0], 'bidPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'bidVol': [13735, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'high': 9.84, 'lastClose': 9.81, 'lastPrice': 9.82, 'lastSettlementPrice': 0.0, 'low': 9.73, 'open': 9.790000000000001, 'openInt': 18, 'pvolume': 110505198, 'settlementPrice': 0.0, 'stime': '20240220145857.000', 'stockStatus': 8, 'time': 1708412337000, 'transactionNum': 52246, 'volume': 1105052}, '20240220145906.000': {'amount': 1080809029.2600002, 'askPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'askVol': [14206, 2650, 0, 0, 0, 0, 0, 0, 0, 0], 'bidPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'bidVol': [14206, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'high': 9.84, 'lastClose': 9.81, 'lastPrice': 9.82, 'lastSettlementPrice': 0.0, 'low': 9.73, 'open': 9.790000000000001, 'openInt': 18, 'pvolume': 110505198, 'settlementPrice': 0.0, 'stime': '20240220145906.000', 'stockStatus': 8, 'time': 1708412346000, 'transactionNum': 52246, 'volume': 1105052}, '20240220145915.000': {'amount': 1080809029.2600002, 'askPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'askVol': [14410, 2671, 0, 0, 0, 0, 0, 0, 0, 0], 'bidPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'bidVol': [14410, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'high': 9.84, 'lastClose': 9.81, 'lastPrice': 9.82, 'lastSettlementPrice': 0.0, 'low': 9.73, 'open': 9.790000000000001, 'openInt': 18, 'pvolume': 110505198, 'settlementPrice': 0.0, 'stime': '20240220145915.000', 'stockStatus': 8, 'time': 1708412355000, 'transactionNum': 52246, 'volume': 1105052}, '20240220145924.000': {'amount': 1080809029.2600002, 'askPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'askVol': [15925, 1564, 0, 0, 0, 0, 0, 0, 0, 0], 'bidPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'bidVol': [15925, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'high': 9.84, 'lastClose': 9.81, 'lastPrice': 9.82, 'lastSettlementPrice': 0.0, 'low': 9.73, 'open': 9.790000000000001, 'openInt': 18, 'pvolume': 110505198, 'settlementPrice': 0.0, 'stime': '20240220145924.000', 'stockStatus': 8, 'time': 1708412364000, 'transactionNum': 52246, 'volume': 1105052}, '20240220145933.000': {'amount': 1080809029.2600002, 'askPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'askVol': [16241, 1873, 0, 0, 0, 0, 0, 0, 0, 0], 'bidPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'bidVol': [16241, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'high': 9.84, 'lastClose': 9.81, 'lastPrice': 9.82, 'lastSettlementPrice': 0.0, 'low': 9.73, 'open': 9.790000000000001, 'openInt': 18, 'pvolume': 110505198, 'settlementPrice': 0.0, 'stime': '20240220145933.000', 'stockStatus': 8, 'time': 1708412373000, 'transactionNum': 52246, 'volume': 1105052}, '20240220145942.000': {'amount': 1080809029.2600002, 'askPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'askVol': [17643, 529, 0, 0, 0, 0, 0, 0, 0, 0], 'bidPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'bidVol': [17643, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'high': 9.84, 'lastClose': 9.81, 'lastPrice': 9.82, 'lastSettlementPrice': 0.0, 'low': 9.73, 'open': 9.790000000000001, 'openInt': 18, 'pvolume': 110505198, 'settlementPrice': 0.0, 'stime': '20240220145942.000', 'stockStatus': 8, 'time': 1708412382000, 'transactionNum': 52246, 'volume': 1105052}, '20240220145951.000': {'amount': 1080809029.2600002, 'askPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'askVol': [18262, 620, 0, 0, 0, 0, 0, 0, 0, 0], 'bidPrice': [9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 'bidVol': [18262, 0, 0, 0, 0, 0, 0, 0, 0, 0], 'high': 9.84, 'lastClose': 9.81, 'lastPrice': 9.82, 'lastSettlementPrice': 0.0, 'low': 9.73, 'open': 9.790000000000001, 'openInt': 18, 'pvolume': 110505198, 'settlementPrice': 0.0, 'stime': '20240220145951.000', 'stockStatus': 8, 'time': 1708412391000, 'transactionNum': 52246, 'volume': 1105052}, '20240220150000.000': {'amount': 1098987813.26, 'askPrice': [9.82, 9.83, 9.84, 9.85, 9.86, 9.87, 9.879999999999999, 9.889999999999999, 9.899999999999999, 9.909999999999998], 'askVol': [5810, 13718, 16260, 14328, 5391, 7251, 11538, 5153, 5390, 1508], 'bidPrice': [9.81, 9.8, 9.790000000000001, 9.780000000000001, 9.770000000000001, 9.760000000000002, 9.750000000000002, 9.740000000000002, 9.730000000000002, 9.720000000000002], 'bidVol': [2123, 6962, 8252, 3011, 3118, 2448, 5289, 3242, 9223, 6510], 'high': 9.84, 'lastClose': 9.81, 'lastPrice': 9.82, 'lastSettlementPrice': 0.0, 'low': 9.73, 'open': 9.790000000000001, 'openInt': 15, 'pvolume': 112356398, 'settlementPrice': 0.0, 'stime': '20240220150000.000', 'stockStatus': 5, 'time': 1708412400000, 'transactionNum': 52729, 'volume': 1123564}}
 十档快照:1 时间:20240220145839.000, 时间戳:1708412319000, 最新价:9.82, 开盘价:9.790000000000001, 最高价:9.84 最低价:9.73, 成交额:1080809029.2600002,成交总量:1105052, 原始成交总量:110505198, 证券状态:8, 持仓量:18,成交笔数:52246,前收盘价:9.81,多档委卖价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委卖量:[12462, 666, 0, 0, 0, 0, 0, 0, 0, 0],多档委买价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委买量:[12462, 0, 0, 0, 0, 0, 0, 0, 0, 0]
 十档快照:2 时间:20240220145848.000, 时间戳:1708412328000, 最新价:9.82, 开盘价:9.790000000000001, 最高价:9.84 最低价:9.73, 成交额:1080809029.2600002,成交总量:1105052, 原始成交总量:110505198, 证券状态:8, 持仓量:18,成交笔数:52246,前收盘价:9.81,多档委卖价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委卖量:[12587, 586, 0, 0, 0, 0, 0, 0, 0, 0],多档委买价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委买量:[12587, 0, 0, 0, 0, 0, 0, 0, 0, 0]
 十档快照:3 时间:20240220145857.000, 时间戳:1708412337000, 最新价:9.82, 开盘价:9.790000000000001, 最高价:9.84 最低价:9.73, 成交额:1080809029.2600002,成交总量:1105052, 原始成交总量:110505198, 证券状态:8, 持仓量:18,成交笔数:52246,前收盘价:9.81,多档委卖价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委卖量:[13735, 2880, 0, 0, 0, 0, 0, 0, 0, 0],多档委买价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委买量:[13735, 0, 0, 0, 0, 0, 0, 0, 0, 0]
 十档快照:4 时间:20240220145906.000, 时间戳:1708412346000, 最新价:9.82, 开盘价:9.790000000000001, 最高价:9.84 最低价:9.73, 成交额:1080809029.2600002,成交总量:1105052, 原始成交总量:110505198, 证券状态:8, 持仓量:18,成交笔数:52246,前收盘价:9.81,多档委卖价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委卖量:[14206, 2650, 0, 0, 0, 0, 0, 0, 0, 0],多档委买价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委买量:[14206, 0, 0, 0, 0, 0, 0, 0, 0, 0]
 十档快照:5 时间:20240220145915.000, 时间戳:1708412355000, 最新价:9.82, 开盘价:9.790000000000001, 最高价:9.84 最低价:9.73, 成交额:1080809029.2600002,成交总量:1105052, 原始成交总量:110505198, 证券状态:8, 持仓量:18,成交笔数:52246,前收盘价:9.81,多档委卖价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委卖量:[14410, 2671, 0, 0, 0, 0, 0, 0, 0, 0],多档委买价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委买量:[14410, 0, 0, 0, 0, 0, 0, 0, 0, 0]
 十档快照:6 时间:20240220145924.000, 时间戳:1708412364000, 最新价:9.82, 开盘价:9.790000000000001, 最高价:9.84 最低价:9.73, 成交额:1080809029.2600002,成交总量:1105052, 原始成交总量:110505198, 证券状态:8, 持仓量:18,成交笔数:52246,前收盘价:9.81,多档委卖价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委卖量:[15925, 1564, 0, 0, 0, 0, 0, 0, 0, 0],多档委买价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委买量:[15925, 0, 0, 0, 0, 0, 0, 0, 0, 0]
 十档快照:7 时间:20240220145933.000, 时间戳:1708412373000, 最新价:9.82, 开盘价:9.790000000000001, 最高价:9.84 最低价:9.73, 成交额:1080809029.2600002,成交总量:1105052, 原始成交总量:110505198, 证券状态:8, 持仓量:18,成交笔数:52246,前收盘价:9.81,多档委卖价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委卖量:[16241, 1873, 0, 0, 0, 0, 0, 0, 0, 0],多档委买价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委买量:[16241, 0, 0, 0, 0, 0, 0, 0, 0, 0]
 十档快照:8 时间:20240220145942.000, 时间戳:1708412382000, 最新价:9.82, 开盘价:9.790000000000001, 最高价:9.84 最低价:9.73, 成交额:1080809029.2600002,成交总量:1105052, 原始成交总量:110505198, 证券状态:8, 持仓量:18,成交笔数:52246,前收盘价:9.81,多档委卖价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委卖量:[17643, 529, 0, 0, 0, 0, 0, 0, 0, 0],多档委买价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委买量:[17643, 0, 0, 0, 0, 0, 0, 0, 0, 0]
 十档快照:9 时间:20240220145951.000, 时间戳:1708412391000, 最新价:9.82, 开盘价:9.790000000000001, 最高价:9.84 最低价:9.73, 成交额:1080809029.2600002,成交总量:1105052, 原始成交总量:110505198, 证券状态:8, 持仓量:18,成交笔数:52246,前收盘价:9.81,多档委卖价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委卖量:[18262, 620, 0, 0, 0, 0, 0, 0, 0, 0],多档委买价:[9.82, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],多档委买量:[18262, 0, 0, 0, 0, 0, 0, 0, 0, 0]
 十档快照:10 时间:20240220150000.000, 时间戳:1708412400000, 最新价:9.82, 开盘价:9.790000000000001, 最高价:9.84 最低价:9.73, 成交额:1098987813.26,成交总量:1123564, 原始成交总量:112356398, 证券状态:5, 持仓量:15,成交笔数:52729,前收盘价:9.81,多档委卖价:[9.82, 9.83, 9.84, 9.85, 9.86, 9.87, 9.879999999999999, 9.889999999999999, 9.899999999999999, 9.909999999999998],多档委卖量:[5810, 13718, 16260, 14328, 5391, 7251, 11538, 5153, 5390, 1508],多档委买价:[9.81, 9.8, 9.790000000000001, 9.780000000000001, 9.770000000000001, 9.760000000000002, 9.750000000000002, 9.740000000000002, 9.730000000000002, 9.720000000000002],多档委买量:[2123, 6962, 8252, 3011, 3118, 2448, 5289, 3242, 9223, 6510]
 逐笔委托:1 时间:20240220145956.680, 时间戳:1708412396680, 委托价:9.83, 委托量:1500, 委托号:33949047 委托类型:1, 委托方向:1,
 逐笔委托:2 时间:20240220145956.730, 时间戳:1708412396730, 委托价:9.82, 委托量:500, 委托号:33949086 委托类型:1, 委托方向:1,
 逐笔委托:3 时间:20240220145956.770, 时间戳:1708412396770, 委托价:9.8, 委托量:300000, 委托号:33949126 委托类型:1, 委托方向:2,
 逐笔委托:4 时间:20240220145956.810, 时间戳:1708412396810, 委托价:9.82, 委托量:300, 委托号:33949158 委托类型:1, 委托方向:1,
 逐笔委托:5 时间:20240220145957.180, 时间戳:1708412397180, 委托价:9.8, 委托量:18600, 委托号:33949592 委托类型:1, 委托方向:2,
 逐笔委托:6 时间:20240220145957.580, 时间戳:1708412397580, 委托价:9.82, 委托量:100, 委托号:33949982 委托类型:1, 委托方向:2,
 逐笔委托:7 时间:20240220145958.300, 时间戳:1708412398300, 委托价:9.8, 委托量:84700, 委托号:33950549 委托类型:1, 委托方向:2,
 逐笔委托:8 时间:20240220145958.320, 时间戳:1708412398320, 委托价:9.83, 委托量:1200, 委托号:33950573 委托类型:1, 委托方向:1,
 逐笔委托:9 时间:20240220145958.450, 时间戳:1708412398450, 委托价:9.81, 委托量:83800, 委托号:33950686 委托类型:1, 委托方向:2,
 逐笔委托:10 时间:20240220145959.100, 时间戳:1708412399100, 委托价:9.83, 委托量:1300, 委托号:33951170 委托类型:1, 委托方向:2,
大单统计: {'bidBigAmount': 152925991.0, 'bidBigVolmue': 156226, 'bidMediumAmount': 124399721.0, 'bidMediumVolmue': 127143, 'bidMostAmount': 177571807.0, 'bidMostVolmue': 181294, 'bidNumber': 12867, 'bidSmallAmount': 81248200.0, 'bidSmallVolmue': 83072, 'ddx': 0.0, 'ddy': 4.03, 'ddz': -0.02, 'netOrder': -374, 'netWithdraw': 16, 'offBigAmount': 145053456.0, 'offBigVolmue': 148447, 'offMediumAmount': 120132514.0, 'offMediumVolmue': 122938, 'offMostAmount': 179460717.0, 'offMostVolmue': 183675, 'offNumber': 13948, 'offSmallAmount': 97078349.0, 'offSmallVolmue': 99424, 'stime': '20240220145636.000', 'time': 1708412196000, 'unactiveBidBigAmount': 181050089.0, 'unactiveBidBigVolmue': 185301, 'unactiveBidMediumAmount': 166479412.0, 'unactiveBidMediumVolmue': 170418, 'unactiveBidMostAmount': 104229355.0, 'unactiveBidMostVolmue': 106597, 'unactiveBidSmallAmount': 89966179.0, 'unactiveBidSmallVolmue': 92168, 'unactiveOffBigAmount': 177098765.0, 'unactiveOffBigVolmue': 180907, 'unactiveOffMediumAmount': 170938705.0, 'unactiveOffMediumVolmue': 174590, 'unactiveOffMostAmount': 78116964.0, 'unactiveOffMostVolmue': 79881, 'unactiveOffSmallAmount': 109991285.0, 'unactiveOffSmallVolmue': 112357, 'withdrawBid': 13979, 'withdrawOff': 9278, 'zjbyBig': 7872534, 'zjbyMedium': 4267206, 'zjbyMost': -1888909, 'zjbyNetInflow': -5579317, 'zjbySmall': -15830148}
大单统计: {'bidBigAmount': 152925991.0, 'bidBigVolmue': 156226, 'bidMediumAmount': 124399721.0, 'bidMediumVolmue': 127143, 'bidMostAmount': 177571807.0, 'bidMostVolmue': 181294, 'bidNumber': 12867, 'bidSmallAmount': 81248200.0, 'bidSmallVolmue': 83072, 'ddx': 0.0, 'ddy': 4.03, 'ddz': -0.02, 'netOrder': -374, 'netWithdraw': 12, 'offBigAmount': 145053456.0, 'offBigVolmue': 148447, 'offMediumAmount': 120132514.0, 'offMediumVolmue': 122938, 'offMostAmount': 179460717.0, 'offMostVolmue': 183675, 'offNumber': 13950, 'offSmallAmount': 97112684.0, 'offSmallVolmue': 99459, 'stime': '20240220145638.000', 'time': 1708412198000, 'unactiveBidBigAmount': 181084424.0, 'unactiveBidBigVolmue': 185336, 'unactiveBidMediumAmount': 166479412.0, 'unactiveBidMediumVolmue': 170418, 'unactiveBidMostAmount': 104229355.0, 'unactiveBidMostVolmue': 106597, 'unactiveBidSmallAmount': 89966179.0, 'unactiveBidSmallVolmue': 92168, 'unactiveOffBigAmount': 177098765.0, 'unactiveOffBigVolmue': 180907, 'unactiveOffMediumAmount': 170938705.0, 'unactiveOffMediumVolmue': 174590, 'unactiveOffMostAmount': 78116964.0, 'unactiveOffMostVolmue': 79881, 'unactiveOffSmallAmount': 109991285.0, 'unactiveOffSmallVolmue': 112357, 'withdrawBid': 13981, 'withdrawOff': 9280, 'zjbyBig': 7872534, 'zjbyMedium': 4267206, 'zjbyMost': -1888909, 'zjbyNetInflow': -5613652, 'zjbySmall': -15864483}
大单统计: {'bidBigAmount': 152925991.0, 'bidBigVolmue': 156226, 'bidMediumAmount': 124499885.0, 'bidMediumVolmue': 127245, 'bidMostAmount': 177571807.0, 'bidMostVolmue': 181294, 'bidNumber': 12872, 'bidSmallAmount': 81264894.0, 'bidSmallVolmue': 83089, 'ddx': 0.0, 'ddy': 4.06, 'ddz': -0.02, 'netOrder': -5, 'netWithdraw': 13, 'offBigAmount': 145053456.0, 'offBigVolmue': 148447, 'offMediumAmount': 120318904.0, 'offMediumVolmue': 123128, 'offMostAmount': 179460717.0, 'offMostVolmue': 183675, 'offNumber': 13962, 'offSmallAmount': 97206860.0, 'offSmallVolmue': 99555, 'stime': '20240220145642.000', 'time': 1708412202000, 'unactiveBidBigAmount': 181363028.0, 'unactiveBidBigVolmue': 185620, 'unactiveBidMediumAmount': 166479412.0, 'unactiveBidMediumVolmue': 170418, 'unactiveBidMostAmount': 104229355.0, 'unactiveBidMostVolmue': 106597, 'unactiveBidSmallAmount': 89968141.0, 'unactiveBidSmallVolmue': 92170, 'unactiveOffBigAmount': 177369797.0, 'unactiveOffBigVolmue': 181183, 'unactiveOffMediumAmount': 170784531.0, 'unactiveOffMediumVolmue': 174433, 'unactiveOffMostAmount': 78116964.0, 'unactiveOffMostVolmue': 79881, 'unactiveOffSmallAmount': 109991285.0, 'unactiveOffSmallVolmue': 112357, 'withdrawBid': 13987, 'withdrawOff': 9283, 'zjbyBig': 7872534, 'zjbyMedium': 4180980, 'zjbyMost': -1888909, 'zjbyNetInflow': -5777360, 'zjbySmall': -15941965}
大单统计: {'bidBigAmount': 152925991.0, 'bidBigVolmue': 156226, 'bidMediumAmount': 124499885.0, 'bidMediumVolmue': 127245, 'bidMostAmount': 177571807.0, 'bidMostVolmue': 181294, 'bidNumber': 12872, 'bidSmallAmount': 81264894.0, 'bidSmallVolmue': 83089, 'ddx': 0.0, 'ddy': 4.06, 'ddz': -0.02, 'netOrder': -5, 'netWithdraw': 11, 'offBigAmount': 145053456.0, 'offBigVolmue': 148447, 'offMediumAmount': 120503332.0, 'offMediumVolmue': 123316, 'offMostAmount': 179460717.0, 'offMostVolmue': 183675, 'offNumber': 13963, 'offSmallAmount': 97206860.0, 'offSmallVolmue': 99555, 'stime': '20240220145643.000', 'time': 1708412203000, 'unactiveBidBigAmount': 181363028.0, 'unactiveBidBigVolmue': 185620, 'unactiveBidMediumAmount': 166562797.0, 'unactiveBidMediumVolmue': 170503, 'unactiveBidMostAmount': 104229355.0, 'unactiveBidMostVolmue': 106597, 'unactiveBidSmallAmount': 90069184.0, 'unactiveBidSmallVolmue': 92273, 'unactiveOffBigAmount': 177369797.0, 'unactiveOffBigVolmue': 181183, 'unactiveOffMediumAmount': 170784531.0, 'unactiveOffMediumVolmue': 174433, 'unactiveOffMostAmount': 78116964.0, 'unactiveOffMostVolmue': 79881, 'unactiveOffSmallAmount': 109991285.0, 'unactiveOffSmallVolmue': 112357, 'withdrawBid': 13989, 'withdrawOff': 9283, 'zjbyBig': 7872534, 'zjbyMedium': 3996552, 'zjbyMost': -1888909, 'zjbyNetInflow': -5961788, 'zjbySmall': -15941965}
大单统计: {'bidBigAmount': 152925991.0, 'bidBigVolmue': 156226, 'bidMediumAmount': 124499885.0, 'bidMediumVolmue': 127245, 'bidMostAmount': 177571807.0, 'bidMostVolmue': 181294, 'bidNumber': 12873, 'bidSmallAmount': 81274714.0, 'bidSmallVolmue': 83099, 'ddx': 0.0, 'ddy': 4.07, 'ddz': -0.02, 'netOrder': 248, 'netWithdraw': 12, 'offBigAmount': 145053456.0, 'offBigVolmue': 148447, 'offMediumAmount': 120503332.0, 'offMediumVolmue': 123316, 'offMostAmount': 179460717.0, 'offMostVolmue': 183675, 'offNumber': 13967, 'offSmallAmount': 97279454.0, 'offSmallVolmue': 99629, 'stime': '20240220145648.000', 'time': 1708412208000, 'unactiveBidBigAmount': 181363028.0, 'unactiveBidBigVolmue': 185620, 'unactiveBidMediumAmount': 166635391.0, 'unactiveBidMediumVolmue': 170577, 'unactiveBidMostAmount': 104229355.0, 'unactiveBidMostVolmue': 106597, 'unactiveBidSmallAmount': 90069184.0, 'unactiveBidSmallVolmue': 92273, 'unactiveOffBigAmount': 177379617.0, 'unactiveOffBigVolmue': 181193, 'unactiveOffMediumAmount': 170784531.0, 'unactiveOffMediumVolmue': 174433, 'unactiveOffMostAmount': 78116964.0, 'unactiveOffMostVolmue': 79881, 'unactiveOffSmallAmount': 109991285.0, 'unactiveOffSmallVolmue': 112357, 'withdrawBid': 13992, 'withdrawOff': 9290, 'zjbyBig': 7872534, 'zjbyMedium': 3996552, 'zjbyMost': -1888909, 'zjbyNetInflow': -6024562, 'zjbySmall': -16004739}
大单统计: {'bidBigAmount': 152925991.0, 'bidBigVolmue': 156226, 'bidMediumAmount': 124499885.0, 'bidMediumVolmue': 127245, 'bidMostAmount': 177571807.0, 'bidMostVolmue': 181294, 'bidNumber': 12875, 'bidSmallAmount': 81313012.0, 'bidSmallVolmue': 83138, 'ddx': 0.0, 'ddy': 4.07, 'ddz': -0.02, 'netOrder': 248, 'netWithdraw': 17, 'offBigAmount': 145053456.0, 'offBigVolmue': 148447, 'offMediumAmount': 120556306.0, 'offMediumVolmue': 123370, 'offMostAmount': 179460717.0, 'offMostVolmue': 183675, 'offNumber': 13968, 'offSmallAmount': 97279454.0, 'offSmallVolmue': 99629, 'stime': '20240220145650.000', 'time': 1708412210000, 'unactiveBidBigAmount': 181565114.0, 'unactiveBidBigVolmue': 185826, 'unactiveBidMediumAmount': 166479412.0, 'unactiveBidMediumVolmue': 170418, 'unactiveBidMostAmount': 104229355.0, 'unactiveBidMostVolmue': 106597, 'unactiveBidSmallAmount': 90076051.0, 'unactiveBidSmallVolmue': 92280, 'unactiveOffBigAmount': 177417915.0, 'unactiveOffBigVolmue': 181232, 'unactiveOffMediumAmount': 170784531.0, 'unactiveOffMediumVolmue': 174433, 'unactiveOffMostAmount': 78116964.0, 'unactiveOffMostVolmue': 79881, 'unactiveOffSmallAmount': 109991285.0, 'unactiveOffSmallVolmue': 112357, 'withdrawBid': 13997, 'withdrawOff': 9292, 'zjbyBig': 7872534, 'zjbyMedium': 3943578, 'zjbyMost': -1888909, 'zjbyNetInflow': -6039238, 'zjbySmall': -15966441}
大单统计: {'bidBigAmount': 152925991.0, 'bidBigVolmue': 156226, 'bidMediumAmount': 124499885.0, 'bidMediumVolmue': 127245, 'bidMostAmount': 177571807.0, 'bidMostVolmue': 181294, 'bidNumber': 12877, 'bidSmallAmount': 81323814.0, 'bidSmallVolmue': 83149, 'ddx': 0.0, 'ddy': 4.07, 'ddz': -0.02, 'netOrder': -6373, 'netWithdraw': 16, 'offBigAmount': 145053456.0, 'offBigVolmue': 148447, 'offMediumAmount': 120611242.0, 'offMediumVolmue': 123426, 'offMostAmount': 179460717.0, 'offMostVolmue': 183675, 'offNumber': 13971, 'offSmallAmount': 97326542.0, 'offSmallVolmue': 99677, 'stime': '20240220145654.000', 'time': 1708412214000, 'unactiveBidBigAmount': 181565114.0, 'unactiveBidBigVolmue': 185826, 'unactiveBidMediumAmount': 166528462.0, 'unactiveBidMediumVolmue': 170468, 'unactiveBidMostAmount': 104229355.0, 'unactiveBidMostVolmue': 106597, 'unactiveBidSmallAmount': 90129025.0, 'unactiveBidSmallVolmue': 92334, 'unactiveOffBigAmount': 177428717.0, 'unactiveOffBigVolmue': 181243, 'unactiveOffMediumAmount': 170784531.0, 'unactiveOffMediumVolmue': 174433, 'unactiveOffMostAmount': 78116964.0, 'unactiveOffMostVolmue': 79881, 'unactiveOffSmallAmount': 109991285.0, 'unactiveOffSmallVolmue': 112357, 'withdrawBid': 13999, 'withdrawOff': 9299, 'zjbyBig': 7872534, 'zjbyMedium': 3888642, 'zjbyMost': -1888909, 'zjbyNetInflow': -6130460, 'zjbySmall': -16002727}
大单统计: {'bidBigAmount': 152925991.0, 'bidBigVolmue': 156226, 'bidMediumAmount': 124499885.0, 'bidMediumVolmue': 127245, 'bidMostAmount': 177571807.0, 'bidMostVolmue': 181294, 'bidNumber': 12877, 'bidSmallAmount': 81323814.0, 'bidSmallVolmue': 83149, 'ddx': 0.0, 'ddy': 4.09, 'ddz': -0.02, 'netOrder': -6373, 'netWithdraw': 15, 'offBigAmount': 145053456.0, 'offBigVolmue': 148447, 'offMediumAmount': 120611242.0, 'offMediumVolmue': 123426, 'offMostAmount': 179460717.0, 'offMostVolmue': 183675, 'offNumber': 13976, 'offSmallAmount': 97372649.0, 'offSmallVolmue': 99724, 'stime': '20240220145656.000', 'time': 1708412216000, 'unactiveBidBigAmount': 181565114.0, 'unactiveBidBigVolmue': 185826, 'unactiveBidMediumAmount': 166577512.0, 'unactiveBidMediumVolmue': 170518, 'unactiveBidMostAmount': 104229355.0, 'unactiveBidMostVolmue': 106597, 'unactiveBidSmallAmount': 90126082.0, 'unactiveBidSmallVolmue': 92331, 'unactiveOffBigAmount': 177428717.0, 'unactiveOffBigVolmue': 181243, 'unactiveOffMediumAmount': 170784531.0, 'unactiveOffMediumVolmue': 174433, 'unactiveOffMostAmount': 78116964.0, 'unactiveOffMostVolmue': 79881, 'unactiveOffSmallAmount': 109991285.0, 'unactiveOffSmallVolmue': 112357, 'withdrawBid': 14002, 'withdrawOff': 9302, 'zjbyBig': 7872534, 'zjbyMedium': 3888642, 'zjbyMost': -1888909, 'zjbyNetInflow': -6176567, 'zjbySmall': -16048834}
大单统计: {'bidBigAmount': 153907941.0, 'bidBigVolmue': 157226, 'bidMediumAmount': 124499885.0, 'bidMediumVolmue': 127245, 'bidMostAmount': 177571807.0, 'bidMostVolmue': 181294, 'bidNumber': 12881, 'bidSmallAmount': 81386627.0, 'bidSmallVolmue': 83213, 'ddx': 0.0, 'ddy': 4.09, 'ddz': -0.02, 'netOrder': -324, 'netWithdraw': 9, 'offBigAmount': 145951071.0, 'offBigVolmue': 149362, 'offMediumAmount': 120611242.0, 'offMediumVolmue': 123426, 'offMostAmount': 179460717.0, 'offMostVolmue': 183675, 'offNumber': 13980, 'offSmallAmount': 97419737.0, 'offSmallVolmue': 99772, 'stime': '20240220145659.000', 'time': 1708412219000, 'unactiveBidBigAmount': 181946723.0, 'unactiveBidBigVolmue': 186215, 'unactiveBidMediumAmount': 167049373.0, 'unactiveBidMediumVolmue': 170999, 'unactiveBidMostAmount': 104229355.0, 'unactiveBidMostVolmue': 106597, 'unactiveBidSmallAmount': 90217315.0, 'unactiveBidSmallVolmue': 92424, 'unactiveOffBigAmount': 178280111.0, 'unactiveOffBigVolmue': 182110, 'unactiveOffMediumAmount': 170956296.0, 'unactiveOffMediumVolmue': 174608, 'unactiveOffMostAmount': 78116964.0, 'unactiveOffMostVolmue': 79881, 'unactiveOffSmallAmount': 110012889.0, 'unactiveOffSmallVolmue': 112379, 'withdrawBid': 14003, 'withdrawOff': 9304, 'zjbyBig': 7956869, 'zjbyMedium': 3888642, 'zjbyMost': -1888909, 'zjbyNetInflow': -6076507, 'zjbySmall': -16033109}
大单统计: {'bidBigAmount': 156870635.0, 'bidBigVolmue': 160243, 'bidMediumAmount': 126389253.0, 'bidMediumVolmue': 129169, 'bidMostAmount': 180761343.0, 'bidMostVolmue': 184542, 'bidNumber': 12970, 'bidSmallAmount': 81947349.0, 'bidSmallVolmue': 83784, 'ddx': 0.0, 'ddy': 4.21, 'ddz': -0.02, 'netOrder': 7661, 'netWithdraw': 9, 'offBigAmount': 148570065.0, 'offBigVolmue': 152029, 'offMediumAmount': 123102576.0, 'offMediumVolmue': 125963, 'offMostAmount': 182394933.0, 'offMostVolmue': 186663, 'offNumber': 14111, 'offSmallAmount': 98951657.0, 'offSmallVolmue': 101332, 'stime': '20240220150000.000', 'time': 1708412400000, 'unactiveBidBigAmount': 184733639.0, 'unactiveBidBigVolmue': 189053, 'unactiveBidMediumAmount': 168611735.0, 'unactiveBidMediumVolmue': 172590, 'unactiveBidMostAmount': 108729861.0, 'unactiveBidMostVolmue': 111180, 'unactiveBidSmallAmount': 90943995.0, 'unactiveBidSmallVolmue': 93164, 'unactiveOffBigAmount': 180480773.0, 'unactiveOffBigVolmue': 184351, 'unactiveOffMediumAmount': 174386422.0, 'unactiveOffMediumVolmue': 178101, 'unactiveOffMostAmount': 79344464.0, 'unactiveOffMostVolmue': 81131, 'unactiveOffSmallAmount': 111756921.0, 'unactiveOffSmallVolmue': 114155, 'withdrawBid': 14003, 'withdrawOff': 9304, 'zjbyBig': 8300569, 'zjbyMedium': 3286676, 'zjbyMost': -1633589, 'zjbyNetInflow': -7050651, 'zjbySmall': -17004307}



```

##### #方法2 - 订阅LV2数据

此方法在发起订阅后，会自动收到所订阅数据，订阅方需要记录订阅函数返回的订阅号，并在不需要订阅时调用unsubscribe_quote反订阅数据，释放资源。

```python
#coding:gbk

def l2_quote_callback(data):
	for s in data:
		print('lv2快照:',s, data[s])

def l2transaction_callback(data):
	for s in data:
		print('逐笔成交',s, data[s])


def l2order_callback(data):
	for s in data:
		print('逐笔委托',s, data[s])

def l2quoteaux_callback(data):
	for s in data:
		print('行情快照补充',s, data[s])


def l2transactioncount_callback(data):
	for s in data:
		print('大单统计',s, data[s])


def l2orderqueue_callback(data):
	for s in data:
		print('委买委卖队列',s, data[s])


def init(C):
	C.stock = C.stockcode + '.' + C.market

	# Level2 逐笔快照
	C.subscribe_quote(C.stock, 'l2quote', result_type='dict', callback=l2_quote_callback)
	# Level2 行情快照补充
	C.subscribe_quote(C.stock, 'l2quoteaux', result_type='dict', callback=l2quoteaux_callback)
	# Level2 逐笔成交
	C.subscribe_quote(C.stock, 'l2transaction', result_type='dict', callback=l2transaction_callback)
	# Level2 逐笔委托
	C.subscribe_quote(C.stock, 'l2order', result_type='dict', callback=l2order_callback)
	# Level2大单统计
	C.subscribe_quote(C.stock, 'l2transactioncount', result_type='dict', callback=l2transactioncount_callback)
	# Level2委买委卖队列
	C.subscribe_quote(C.stock, 'l2orderqueue', result_type='dict', callback=l2orderqueue_callback)

def handlebar(C):
	return


```

```python
行情快照补充 000001.SZ {'time': 1708412400000, 'stime': '20240220150000.000', 'avgBidPrice': 9.59, 'totalBidQuantity': 109458, 'avgOffPrice': 10.22, 'totalOffQuantity': 246790, 'withdrawBidQuantity': 0, 'withdrawBidAmount': 0.0, 'withdrawOffQuantity': 0, 'withdrawOffAmount': 0.0}
lv2快照: 000001.SZ {'time': 1708412400000, 'stime': '20240220150000.000', 'lastPrice': 9.82, 'amount': 1098987813.26, 'volume': 1123564, 'pvolume': 112356398, 'openInt': 15, 'stockStatus': 5, 'lastSettlementPrice': 0.0, 'open': 9.790000000000001, 'high': 9.84, 'low': 9.73, 'settlementPrice': 0.0, 'lastClose': 9.81, 'transactionNum': 52729, 'askPrice': [9.82, 9.83, 9.84, 9.85, 9.86, 9.87, 9.879999999999999, 9.889999999999999, 9.899999999999999, 9.909999999999998], 'bidPrice': [9.81, 9.8, 9.790000000000001, 9.780000000000001, 9.770000000000001, 9.760000000000002, 9.750000000000002, 9.740000000000002, 9.730000000000002, 9.720000000000002], 'askVol': [5810, 13718, 16260, 14328, 5391, 7251, 11538, 5153, 5390, 1508], 'bidVol': [2123, 6962, 8252, 3011, 3118, 2448, 5289, 3242, 9223, 6510]}
委买委卖队列 000001.SZ {'time': 1708412400000, 'stime': '20240220150000.000', 'bidLevelPrice': 9.81, 'bidLevelVolume': [604, 5, 115, 10, 9, 5, 10, 1, 2, 12, 8, 5, 4, 50, 40, 100, 10, 5, 100, 52, 26, 29, 20, 2, 20, 5, 10, 10, 10, 115, 5, 239, 388, 6, 68, 23], 'offerLevelPrice': 9.82, 'offerLevelVolume': [58, 5, 10, 10, 5, 10, 30, 10, 8, 4, 65, 2, 10, 1, 1, 15, 20, 5, 20, 19, 39, 29, 20, 7, 20, 126, 4, 2, 30, 20, 30, 2, 50, 3, 1, 10, 90, 10, 1, 4, 10, 10, 20, 5, 5, 2, 104, 2, 4, 65]}
大单统计 000001.SZ {'time': 1708412400000, 'stime': '20240220150000.000', 'bidNumber': 12970, 'bidMostVolmue': 184542, 'bidBigVolmue': 160243, 'bidMediumVolmue': 129169, 'bidSmallVolmue': 83784, 'offNumber': 14111, 'offMostVolmue': 186663, 'offBigVolmue': 152029, 'offMediumVolmue': 125963, 'offSmallVolmue': 101332, 'bidMostAmount': 180761343.0, 'bidBigAmount': 156870635.0, 'bidMediumAmount': 126389253.0, 'bidSmallAmount': 81947349.0, 'offMostAmount': 182394933.0, 'offBigAmount': 148570065.0, 'offMediumAmount': 123102576.0, 'offSmallAmount': 98951657.0, 'ddx': 0.0, 'ddy': 4.21, 'ddz': -0.02, 'zjbyNetInflow': -7050651, 'zjbyMost': -1633589, 'zjbyBig': 8300569, 'zjbyMedium': 3286676, 'zjbySmall': -17004307, 'netOrder': 7661, 'netWithdraw': 9, 'withdrawBid': 14003, 'withdrawOff': 9304, 'unactiveBidMostVolmue': 111180, 'unactiveBidBigVolmue': 189053, 'unactiveBidMediumVolmue': 172590, 'unactiveBidSmallVolmue': 93164, 'unactiveOffMostVolmue': 81131, 'unactiveOffBigVolmue': 184351, 'unactiveOffMediumVolmue': 178101, 'unactiveOffSmallVolmue': 114155, 'unactiveBidMostAmount': 108729861.0, 'unactiveBidBigAmount': 184733639.0, 'unactiveBidMediumAmount': 168611735.0, 'unactiveBidSmallAmount': 90943995.0, 'unactiveOffMostAmount': 79344464.0, 'unactiveOffBigAmount': 180480773.0, 'unactiveOffMediumAmount': 174386422.0, 'unactiveOffSmallAmount': 111756921.0}

```

#### #使用 Lv1 全推数据计算全市场涨幅

```python
#coding:gbk

import time

class a():pass

A = a()

def init(C):
	A.hsa = C.get_stock_list_in_sector('沪深A股') + C.get_stock_list_in_sector('京市A股')
	print('股票池大小', len(A.hsa))
	A.vol_dict = {}
	for stock in A.hsa:
			A.vol_dict[stock] = C.get_last_volume(stock)
	C.run_time("f","3nSecond","2019-10-14 13:20:00")


def to_zw(a):
	'''0.中文价格字符串'''
	import numpy as np
	if np.isnan(a):
			return '问题数据'
	if abs(a) < 1000:
			print(a, str(round(int(a) / 1000.0, 2)) + "千")
			return str(round(int(a) / 1000.0, 2)) + "千"
	if abs(a) < 10000:
			return str(int(a))[0] + "千"
	if abs(a) < 100000000:
			return str(int(a))[:-4] + "万" + str(int(a))[-4]
	return f"{int(a / 100000000)}亿"



def f(C):
	t0 = time.time()
	full_tick = C.get_full_tick(A.hsa)
	total_market_value = 0
	total_ratio = 0
	count = 0
	total_amount = 0
	ratio_list = []
	for stock in A.hsa:
			ratio = full_tick[stock]['lastPrice'] / full_tick[stock]['lastClose'] - 1
			amount = full_tick[stock]['amount']
			total_amount += amount
			rise_price = round(full_tick[stock]['lastClose'] *1.2,2) if stock[0] == '3' or stock[:3] == '688' else round(full_tick[stock]['lastClose'] *1.1,2)
			#如果要打印涨停品种
			#if abs(full_tick[stock]['lastPrice'] - rise_price) <0.01:
			#        print(f"涨停品种 {stock} {C.get_stock_name(stock)}")
			market_value = full_tick[stock]['lastPrice'] * A.vol_dict[stock]
			total_ratio += ratio * market_value
			total_market_value += market_value
			count += 1
			ratio_list.append(ratio)
	#print(count)
	total_ratio /= total_market_value
	total_ratio *= 100
	middle  = int(len(ratio_list) / 2)
	middle_ratio = ratio_list[middle]
	rise_num = len([i for i in ratio_list if i > 0])
	down_num = len([i for i in ratio_list if i < 0])
	print(f'A股加权涨幅 {round(total_ratio,2)}% 涨幅中位数 {round(middle_ratio,2)}% {rise_num}个上涨 {down_num}个下跌 成交金额 {to_zw(total_amount)} 耗时{round(time.time()- t0,5)}秒')


```

#### #在行情回调函数里处理动态行情

ContextInfo.subscribe_quote - 订阅行情函数说明行情回调函数字段说明

```python
#coding:gbk

sub_nums = []


def init(C):
	global sub_nums

	# def on_quote(data1， data2): # 错误写法
	def on_quote(data):
		for s in data:
			q = data[s]
			print(type(q), q)
			
	stocks = [C.stockcode + '.' + C.market]  # 获取到当前主图股票代码
	for s in stocks:
		num = C.subscribe_quote(s, period='1d',  
						  dividend_type='none',
						  result_type='dict',  # 回调函数的行情数据格式
						  callback=on_quote  # 指定一个自定义的函数接收行情，自定义的函数只能有一个位置参数
						)
		sub_nums.append(num)


def stop(C):
	# 反订阅
	for num in sub_nums:
		C.unsubscribe_quote(num)

```

#### #python写入扩展数据

```python
#### coding:gbk
'''
python写扩展数据，投研接口
'''

def init(C):
    # 创建扩展数据
    extencd_name  = 'test' # 创建名为test的扩展数据
    create_extend_data# (父节点, 扩展数据名称, 是否覆盖)
    C.extencd_name = create_extend_data('扩展数据', extencd_name, True)
    

def handlebar(C):
    if C.is_last_bar():
        data = {'SH600177': 0.43, 'SZ000767': 0.18, 'SH600362': 0.27, 'SH600171': 0.25, 'SH600170': 0.18, 'SH600073': 0.13, 'SZ000768': 0.17, 'SH600282': 0.19, 'SH600601': 0.42, 'SH600569': 0.26, 'SZ000401': 0.21, 'SH600602': 0.17, 'SZ000806': 0.13, 'SZ000807': 0.15, 'SH600608': 0.08, 'SH600874': 0.09, 'SZ000825': 0.44, 'SZ000652': 0.19, 'SH600078': 0.11, 'SH600871': 0.1, 'SZ000573': 0.1, 'SZ000520': 0.14, 'SH600879': 0.43, 'SZ000960': 0.2, 'SH600597': 0.21, 'SZ000550': 0.1, 'SH600591': 0.14, 'SZ000059': 0.13, 'SH600215': 0.12, 'SZ000968': 0.11, 'SZ000969': 0.14, 'SZ000568': 0.22, 'SH600598': 0.22, 'SH600028': 1.85, 'SH600270': 0.27, 'SH600060': 0.22, 'SH600062': 0.15, 'SH600779': 0.14, 'SH600997': 0.2, 'SZ000707': 0.12, 'SH600068': 0.16, 'SH600770': 0.14, 'SZ000680': 0.14, 'SH600674': 0.1, 'SH600675': 0.25, 'SZ000488': 0.28, 'SZ000012': 0.11, 'SH600863': 0.17, 'SZ000429': 0.17, 'SH600027': 0.32, 'SH600866': 0.13, 'SH600001': 0.43, 'SZ000636': 0.11, 'SH600900': 2.73, 'SH600600': 0.31, 'SH600895': 0.26, 'SH600029': 0.43, 'SH600020': 0.24, 'SH600205': 0.39, 'SH600688': 0.76, 'SH600207': 0.1, 'SZ000970': 0.3, 'SZ000601': 0.19, 'SH600200': 0.35, 'SZ000975': 0.08, 'SZ000538': 0.39, 'SZ000422': 0.14, 'SZ000858': 0.88, 'SZ000651': 0.44, 'SH600780': 0.21, 'SH600007': 0.11, 'SH600016': 2.36, 'SZ000866': 0.84, 'SH600267': 0.12, 'SH600266': 0.16, 'SH600786': 0.27, 'SZ000406': 0.39, 'SH600269': 0.47, 'SZ000528': 0.19, 'SH600694': 0.51, 'SZ000786': 0.14, 'SH600004': 0.4, 'SH600663': 0.25, 'SH600662': 0.21, 'SH600548': 0.11, 'SH600383': 0.42, 'SH600357': 0.12, 'SH600705': 0.13, 'SH600812': 0.18, 'SH600707': 0.06, 'SZ000895': 0.49, 'SZ000898': 0.68, 'SZ000400': 0.17, 'SZ000607': 0.1, 'SH600894': 0.1, 'SH600418': 0.4, 'SZ000061': 0.15, 'SH600653': 0.31, 'SZ000682': 0.17, 'SZ000543': 0.07, 'SZ000541': 0.25, 'SH600377': 0.12, 'SZ000949': 0.06, 'SH600256': 0.17, 'SH600006': 0.23, 'SH600005': 1.13, 'SH600790': 0.1, 'SH600797': 0.2, 'SH600002': 0.51, 'SH600795': 0.49, 'SH600000': 1.64, 'SH600652': 0.17, 'SH600121': 0.13, 'SH600123': 0.3, 'SH600125': 0.27, 'SH600126': 0.12, 'SH600008': 0.51, 'SZ000016': 0.14, 'SH600550': 0.24, 'SH600718': 0.16, 'SH600654': 0.2, 'SZ000157': 0.2, 'SH600808': 0.42, 'SZ000666': 0.1, 'SH600805': 0.11, 'SZ000527': 0.39, 'SH600717': 0.5, 'SH600399': 0.07, 'SZ000828': 0.14, 'SZ000959': 0.17, 'SZ000729': 0.29, 'SH600098': 0.43, 'SZ000886': 0.09, 'SZ000099': 0.13, 'SZ000800': 0.29, 'SH600096': 0.29, 'SZ001872': 0.17, 'SH600091': 0.12, 'SZ000956': 0.41, 'SH600887': 0.63, 'SH600886': 0.2, 'SH600884': 0.12, 'SH600308': 0.32, 'SH600309': 0.64, 'SH600881': 0.21, 'SH600307': 0.14, 'SZ000069': 0.8, 'SZ000068': 0.1, 'SH600153': 0.19, 'SZ000792': 0.55, 'SZ000060': 0.38, 'SZ000002': 2.25, 'SZ000001': 1.25, 'SH600138': 0.1, 'SH600649': 0.44, 'SH600015': 0.99, 'SZ000533': 0.07, 'SZ000009': 0.24, 'SH600408': 0.09, 'SZ000778': 0.23, 'SH600643': 0.17, 'SH600642': 0.71, 'SH600832': 0.71, 'SZ000089': 0.36, 'SZ000088': 0.44, 'SZ000539': 0.3, 'SH600835': 0.19, 'SH600726': 0.09, 'SH600010': 0.42, 'SH600724': 0.16, 'SH600839': 0.61, 'SH600011': 0.38, 'SH600012': 0.27, 'SH600089': 0.23, 'SH600088': 0.12, 'SH600087': 0.12, 'SH600085': 0.38, 'SZ000927': 0.2, 'SZ000920': 0.11, 'SZ000962': 0.13, 'SZ000559': 0.16, 'SH600050': 2.98, 'SZ000708': 0.09, 'SZ000503': 0.36, 'SZ000839': 0.44, 'SZ000717': 0.28, 'SZ000100': 0.31, 'SZ000036': 0.18, 'SZ000878': 0.24, 'SZ000511': 0.09, 'SZ000410': 0.19, 'SH600033': 0.24, 'SH600108': 0.13, 'SZ000031': 0.21, 'SZ000507': 0.09, 'SH600104': 0.78, 'SZ002024': 0.45, 'SH600102': 0.18, 'SH600103': 0.14, 'SH600100': 0.41, 'SH600019': 2.84, 'SH600009': 1.5, 'SH600639': 0.19, 'SZ000709': 0.34, 'SH600820': 0.14, 'SZ000571': 0.1, 'SH600739': 0.13, 'SH600631': 0.25, 'SH600021': 0.24, 'SH600635': 0.22, 'SH600637': 0.15, 'SZ000733': 0.09, 'SZ000780': 0.09, 'SH600210': 0.25, 'SZ000939': 0.12, 'SZ000937': 0.26, 'SZ000875': 0.15, 'SZ000933': 0.22, 'SZ000932': 0.51, 'SZ000659': 0.15, 'SZ000930': 0.38, 'SH600320': 0.8, 'SZ000822': 0.17, 'SZ000726': 0.14, 'SZ000727': 0.1, 'SZ000725': 0.13, 'SH600380': 0.14, 'SH600030': 0.63, 'SH600031': 0.16, 'SH600036': 3.93, 'SH600037': 0.62, 'SH600035': 0.16, 'SH600058': 0.2, 'SH600110': 0.13, 'SH600508': 0.19, 'SZ000402': 0.62, 'SH600115': 0.1, 'SH600117': 0.13, 'SZ000423': 0.22, 'SH600348': 0.34, 'SZ000518': 0.14, 'SH600500': 0.26, 'SH600660': 0.37, 'SH600057': 0.09, 'SH600744': 0.12, 'SH600747': 0.11, 'SH600740': 0.09, 'SH600741': 0.17, 'SH600621': 0.11, 'SZ000698': 0.14, 'SH600851': 0.19, 'SZ000900': 0.28, 'SH600854': 0.1, 'SH600868': 0.25, 'SH600428': 0.3, 'SZ000630': 0.36, 'SH600811': 0.3, 'SZ000735': 0.1, 'SZ000737': 0.09, 'SZ000066': 0.19, 'SH600331': 0.25, 'SH600183': 0.27, 'SH600333': 0.1, 'SZ000581': 0.25, 'SZ000425': 0.11, 'SZ000983': 0.49, 'SH600236': 0.25, 'SH600026': 0.45, 'SH600339': 0.08, 'SH600231': 0.16, 'SH600188': 0.27, 'SH600022': 0.2, 'SH600166': 0.08, 'SH600350': 0.37, 'SH600519': 1.14, 'SZ000063': 1.49, 'SH600690': 0.44, 'SZ000758': 0.24, 'SH600296': 0.26, 'SH601607': 0.17, 'SHT00018': 0.8, 'SZ000039': 0.78, 'SZ000599': 0.1, 'SH600198': 0.21, 'SZ000917': 0.15, 'SZ000916': 0.22, 'SZ000912': 0.21, 'SH600190': 0.11, 'SH600196': 0.25, 'SH600583': 0.54, 'SH600581': 0.12, 'SZ000027': 0.6, 'SZ000629': 0.52, 'SH600585': 0.32, 'SZ000021': 0.26, 'SZ000625': 0.25, 'SZ000623': 0.18, 'SZ000024': 0.42, 'SH600221': 0.13, 'SH600220': 0.17}
        timetag = C.get_bar_timetag(C.barpos)
        stock_list = list(data.keys())
        print(stock_list)

        #设置需要写入的扩展数据股票列表
        #reset_extend_data_stock_list(扩展数据名称, 股票列表)
        reset_extend_data_stock_list(C.extencd_name, stock_list)
        # 执行写入扩展数据
        # set_extend_data_value（扩展数据名称，时间戳(毫秒)，数据）
        set_extend_data_value(C.extencd_name, timetag, data)  
        print('写入完成')


```

###### #扩展数据展示

#### #每1分钟统计一次市场涨跌情况

```python
#### coding:gbk
import datetime as dt
def on_timer(ContextInfo):
    ls = globals().get("stock_list")
    now_time = dt.datetime.now().strftime("%Y%m%d %H:%M:%S")
    # 取tick数据
    ticks = ContextInfo.get_full_tick(ls)
    
    # 涨跌统计,并去除停牌股
    profit_ls = [i for i in ticks if ticks[i]["lastPrice"] > ticks[i]["lastClose"] and ticks[i]["openInt"] != 1]
    loss_ls = [i for i in ticks if ticks[i]["lastPrice"] < ticks[i]["lastClose"] and ticks[i]["openInt"] != 1]
    print(f"{now_time}: 涨家数{len(profit_ls)}; 跌家数{len(loss_ls)}")

def init(ContextInfo):
    globals()["stock_list"] = get_stock_list_in_sector("沪深京A股")
    # 自2023-12-31 23:59:59后每60s运行一次on_timer
    tid=ContextInfo.schedule_run(on_timer,'20231231235959',3,dt.timedelta(seconds=60),'my_timer')
    # 取消任务组为"my_timer"的任务
    # # ContextInfo.cancel_schedule_run('my_timer')

    # 关于schedule_run函数的用法请阅读文档http://dict.thinktrader.net/innerApi/system_function.html?id=7zqjlm#contextinfo-schedule-run-%E8%AE%BE%E7%BD%AE%E5%AE%9A%E6%97%B6%E5%99%A8
    

```

##### #交易下单示例

###### #按品种划分

#### #股票

```python
#coding:gbk
def handlebar(ContextInfo):
    if not ContextInfo.is_last_bar():
        return
    # 单股单账号股票最新价买入 100 股（1 手）   
    passorder(23, 1101, 'test', '600000.SH', 5, 0, 100, '',1,'',ContextInfo)
    # 单股单账号股票最新价卖出 100 股（1 手）   
    passorder(24, 1101, 'test', '600000.SH', 5, 0, 100, '',1,'',ContextInfo)
    # 单股单账号沪市股票市价买入 100 股（1 手），沪市市价存在保护限价，Price参数为保护限价，买入为投资者能够接受的最高买价，填0会自动填为涨停价
    passorder(23, 1101, 'test', '600000.SH', 42, 0, 100, '',1,'',ContextInfo)
    # 单股单账号沪市股票市价卖出 100 股（1 手），沪市市价存在保护限价，Price参数为保护限价，卖出为投资者能够接受的最低卖价，填0会自动填为跌停价
    passorder(24, 1101, 'test', '600000.SH', 42, 0, 100, '',1,'',ContextInfo)
    # 单股单账号京市股票最新价买入 101 股（1 手零 1 股）   
    passorder(23, 1101, 'test', '430047.BJ', 5, 0, 101, '',1,'',ContextInfo)
    # 单股单账号京市股票最新价卖出 101 股（1 手零 1 股）  
    passorder(24, 1101, 'test', '430047.BJ', 5, 0, 101, '',1,'',ContextInfo)

```

#### #基金

```python
def handlebar(ContextInfo):
    if not ContextInfo.is_last_bar():
        return

    # 申购 中证500指数ETF  
    passorder(60, 1101, 'test', '510030.SH', 5, 0, 1, 2, ContextInfo)  
    
    # 赎回 中证500指数ETF
    passorder(61, 1101, 'test', '510030.SH', 5, 0, 1, 2, ContextInfo)  


```

#### #两融

```python
#coding:gbk
def handlebar(ContextInfo):
    if not ContextInfo.is_last_bar():
        return
    target = '000001.SZ'
    # 单股单账号股票指定价担保品买入 100 股（1 手）  
    passorder(33, 1101, 'test', target, 11, 7, 100, ContextInfo)
    # 单股单账号股票指定价融资买入 100 股（1 手）  
    passorder(27, 1101, 'test', target, 11, 7, 100, ContextInfo)

```

#### #期货

```python
#coding:gbk
def handlebar(ContextInfo):
    if not ContextInfo.is_last_bar():
        return
	
    # 单股单账号期货最新价开多螺纹钢2401 10 手
	target = 'rb2401.SF'
    passorder(0, 1101, 'test', target, 5, -1, 10, 1, ContextInfo)

    
    # 单股单账号期货指定价开空甲醇2401 10 手
	target = 'MA401.ZF'
    passorder(3, 1101, 'test', target, 11, 3000, 10, 1, ContextInfo)


    #期货四键平多300股指2311,优先平今 2手
	target = 'IF2311.IF'
	passorder(6, 1101, 'test', target, 5, -1, 2, 1, ContextInfo)
    

```

#### #期权

```python
#coding:gbk
def handlebar(ContextInfo):
    if not ContextInfo.is_last_bar():
        return
	target = '10005330.SHO' # 50ETF购12月2450合约

    # 单股单账号用最新价买入开仓期权合约target 2张
    passorder(50, 1101, 'test', target, 5, -1, 2, 1, ContextInfo)
    
    # 单股单账号用最新价卖出平仓期权合约target 2张
    passorder(51, 1101, 'test', target, 5, -1, 2, 1, ContextInfo)


```

#### #新股申购

```python
#coding:gbk
def init(C):
	ipoStock=get_ipo_data("STOCK")#返回新股信息
	print(ipoStock)
	accont = '123456789'
	for stock in ipoStock:
		ipo_price = ipoStock[stock]['issuePrice'] # 发行价
		maxPurchaseNum = ipoStock[stock]['maxPurchaseNum'] # 可申购额度
		passorder(23,1101, accont, stock,11,ipo_price, maxPurchaseNum,'新股申购',2,stock,C)


```

#### #债券

```python
#coding:gbk
def handlebar(ContextInfo):
    if not ContextInfo.is_last_bar():
        return
    # 单股单账号最新价可转债买入 20张
    passorder(23, 1101, 'test', '128123.SZ', 5, -1, 10, 1, ContextInfo)
    


```

#### #ETF

```python
#coding:gbk
def handlebar(ContextInfo):
    if not ContextInfo.is_last_bar():
        return
    # 单股单账号 最新价买入上证etf 2000份
    passorder(23, 1101, 'test', '510050.SH', 5, -1, 2000, ContextInfo)
   

```

#### #组合交易

一键买卖（一篮子下单）

功能描述：该示例演示如何用python进行一揽子股票买卖的交易操作

代码示例：

```python
#coding:gbk

def init(C):
	
	table=[
			{'stock':'600000.SH','weight':0.11,'quantity':100,'optType':23},
			{'stock':'600028.SH','weight':0.11,'quantity':200,'optType':24},
		]
	basket={'name':'basket1','stocks':table}
	set_basket(basket)
	# 按篮子数量下单， 下2份 # 即下两倍篮子
	pice = 2
	passorder(35,  #一键买卖
			2101,  # 表示按股票数量下单
			account,
			'basket1',  # 篮子名称
			5, # 最新价下单
			1,  # 价格，最新价时 该参数无效，需要填任意数占位
			pice, # 篮子份数
			'',2,'strReMark',C)
	
	# 按篮子权重下单
	table=[
			{'stock':'600000.SH','weight':0.4,'quantity':0,'optType':23}, # 40%
			{'stock':'600028.SH','weight':0.6,'quantity':0,'optType':24}, # 60%
		]
	basket={'name':'basket2','stocks':table}
	set_basket(basket)
	# 按组合权重 总额10000元
	money = 10000
	passorder(35,2102,account,'basket2',5,1,money,'',2,'strReMark',C)

```

#### #组合套利交易

提示

（accountID、orderType特殊设置）

用法

释义：

参数

| 参数名称 | 描述 |
| --- | --- |
| accountID | 'stockAccountID, futureAccountID' |
| orderCode | 'basketName, futureName' |
| hedgeRatio | 套利比例（0 ~ 2 之间值，相当于 %0 至 200% 套利） |
| volume | 份数 \ 资金 \ 比例 |
| orderType | 参考下方orderType-下单方式（特殊设置） |

orderType - 下单方式（特殊设置）

| 编号 | 项目 |
| --- | --- |
| 2331 | 组合、套利、合约价值自动套利、按组合股票数量方式下单 |
| 2332 | 组合、套利、按合约价值自动套利、按组合股票权重方式下单 |
| 2333 | 组合、套利、按合约价值自动套利、按账号可用方式下单 |

示例

```python

```

```python

```

###### #按功能划分

#### #passorder 下单函数

本示例用于演示K线走完下单及立即下单的参数写法差异，旨在帮助您了解如何快速实现下单操作。

```python
#coding:gbk
c = 0
s = '000001.SZ'
def init(ContextInfo):
	# 立即下单 用最新价买入股票s 100股，且指定投资备注
	passorder(23,1101,account,s,5,0,100,'1',2,'tzbz',ContextInfo) 
	pass


def handlebar(ContextInfo):
	if not ContextInfo.is_last_bar():
		#历史k线不应该发出实盘信号 跳过
		return

	if ContextInfo.is_last_bar():
		global c
		c +=1 
		if c ==1:
			# 用14.00元限价买入股票s 100股
			passorder(23,1101,account,s,11,14.00,100,1,ContextInfo)  # 当前k线为最新k线 则立即下单
			# 用最新价限价买入股票s 100股
			passorder(23,1101,account,s,5,-1,100,0,ContextInfo)  # K线走完下单
			# 用最新价限价买入股票s 1000元
			passorder(23, 1102, account, s, 5, 0,1000, 2, ContextInfo)  # 不管是不是最新K线，立即下单

```

#### #集合竞价下单

本示例演示了利用定时器函数和passorder下单函数在集合竞价期间以指定价买入平安银行100股。

```python
#coding:gbk

import time
c = 0
s = '000001.SZ'
def init(ContextInfo):
	# 设置定时器，历史时间表示会在一次间隔时间后开始调用回调函数 比如本例中 5秒后会后第一次触发myHandlebar调用 之后五秒触发一次
	ContextInfo.run_time("myHandlebar","5nSecond","2019-10-14 13:20:00")


def myHandlebar(ContextInfo):
	global c
	now = time.strftime('%H%M%S')
	if c ==0 and '092500' >= now >= '091500':
		c += 1
		passorder(23,1101,account,s,11,14.00,100,2,ContextInfo) # 立即下单

def handlebar(ContextInfo):
	return

```

#### #止盈止损示例

```python

#coding:gbk

"""
1.账户内所有股票，当股价低于买入价10%止损卖出。
2.账户内所有股票，当股价高于前一天的收盘价10%时，开始监控一旦股价炸板（开板），以买三价卖出
"""

def init(C):
	C.ratio = 1
	if accountType == 'STOCK':
		C.sell_code = 24
	if accountType == 'CREDIT':
		C.sell_code = 34
	C.spare_list = C.get_stock_list_in_sector('不卖品种')

def handlebar(C):
	if not C.is_last_bar():
		return
	holdings = get_trade_detail_data(account, accountType, 'position')
	stock_list = [holding.m_strInstrumentID + '.' + holding.m_strExchangeID for holding in holdings]
	if stock_list:
		full_tick = C.get_full_tick(stock_list)
		for holding in holdings:
			stock = holding.m_strInstrumentID + '.' + holding.m_strExchangeID
			rate = holding.m_dProfitRate
			volume = holding.m_nCanUseVolume
			if not volume >= 100:
				continue
			if stock in C.spare_list:
				continue
			if rate < -0.1:
				msg = f'{stock} 盈亏比例 {rate} 小于-10% 卖出 {volume}股'
				print(msg)
				passorder(C.sell_code, 1101, account, stock, 14, -1, volume, '减仓模型', 2, msg, C)
				continue
			if stock in full_tick:
				current_price = full_tick[stock]['lastPrice']
				pre_price = full_tick[stock]['lastClose']
				high_price = full_tick[stock]['high']
				stop_price = pre_price * 1.2 if stock[:2] in ['30', '68'] else pre_price * 1.1
				stop_price = round(stop_price, 2)
				ask_price_3 = full_tick[stock]['bidPrice'][2]
				if not ask_price_3:
					print(f"{stock} {full_tick[stock]} 未取到三档盘口价 请检查客户端右下角 行情界面 是否选择了五档行情 本次跳过卖出")
					continue
				if high_price == stop_price and current_price < stop_price:
					msg = f"{stock} 涨停后 开板 卖出 {volume}股"
					print(msg)
					passorder(C.sell_code, 1101, account, stock, 14, -1, volume, '减仓模型', 2, msg, C)
					continue



```

#### #passorder 下算法单函数

本示例由于演示如何下达算法单，具体算法参数请参考迅投投研平台客户端参数说明。

```python
#coding:gbk
import time

def init(C):
	userparam={
	'OrderType':1,  #表示要下算法
	'PriceType':0, # 卖5价下单
	'MaxOrderCount':12, # 最大委托次数
	'SuperPriceType':0,  # 超价类型，0表示按比例
	'SuperPriceRate':0.02,  # 超价2%下单
	'VolumeRate':0.1,  # 单笔下单比率 每次拆10%
	'VolumeType': 10,  # 单笔基准量类型
	'SingleNumMax':1000000,  # 单笔拆单最大值
	'PriceRangeType':0,  # 波动区间类型
	'PriceRangeRate':1,  # 波动区间值
	'ValidTimeType':1,  # 有效时间类型 1 表示按执行时间
	'ValidTimeStart':int(time.time()),  # 算法开始时间
	'ValidTimeEnd':int(time.time()+60*60),  # 算法结束时间
	'PlaceOrderInterval':10, # 报撤间隔
	'UndealtEntrustRule':0, # 未成委托处理数值 用卖5加挂单
	}
	target_vol = 2000000  # 股， 算法目标总量
	algo_passorder(23, 1101, account, '600000.SH', -1, -1, target_vol, '', 2, '普通算法', userparam, C)
	print('finish')
def handlebar(C):
	pass

```

#### #如何使用投资备注

投资备注功能是模型下单时指定的任意字符串(长度小于24)，即passorder的userOrderId参数，可以用于匹配委托或成交。有且只有passorder， algo_passorder, smart_algo_passorder下单函数支持投资备注功能。

```python
#### encoding:gbk

note = 0

def get_new_note():
	global note
	note += 1
	return str(note)

def init(ContextInfo):
	ContextInfo.set_account(account)
	passorder(23, 1101, account, '000001.SZ', 5 ,0, 100, '', 2, get_new_note(), ContextInfo)

	orders = get_trade_detail_data(account, accountType, 'order')
	remark = [o.m_strRemark for o in orders]
	sysid_list = [o.m_strOrderSysID for o in orders]
	print(remark)



def handlebar(C):
	pass


def order_callback(C, O):
	print(O.m_strRemark, O.m_strOrderSysID)

    
def deal_callback(C, D):
	print(D.m_strRemark, D.m_strOrderSysID)

```

#### #如何获取委托持仓及资金数据

本示例用于演示如何通过函数获取指定账户的委托、持仓、资金数据。

```python
#coding:gbk


def to_dict(obj):
	attr_dict = {}
	for attr in dir(obj):
		try:
			if attr[:2] == 'm_':
				attr_dict[attr] = getattr(obj, attr)
		except:
			pass
	return attr_dict


def init(C):
	pass
	#orders, deals, positions, accounts = query_info(C)


def handlebar(C):
	if not C.is_last_bar():
		return
	orders, deals, positions, accounts = query_info(C)


def query_info(C):
	orders = get_trade_detail_data('8000000213', 'stock', 'order')
	for o in orders:
		print(f'股票代码: {o.m_strInstrumentID}, 市场类型: {o.m_strExchangeID}, 证券名称: {o.m_strInstrumentName}, 买卖方向: {o.m_nOffsetFlag}',
		f'委托数量: {o.m_nVolumeTotalOriginal}, 成交均价: {o.m_dTradedPrice}, 成交数量: {o.m_nVolumeTraded}, 成交金额:{o.m_dTradeAmount}')


	deals = get_trade_detail_data('8000000213', 'stock', 'deal')
	for dt in deals:
		print(f'股票代码: {dt.m_strInstrumentID}, 市场类型: {dt.m_strExchangeID}, 证券名称: {dt.m_strInstrumentName}, 买卖方向: {dt.m_nOffsetFlag}', 
		f'成交价格: {dt.m_dPrice}, 成交数量: {dt.m_nVolume}, 成交金额: {dt.m_dTradeAmount}')

	positions = get_trade_detail_data('8000000213', 'stock', 'position')
	for dt in positions:
		print(f'股票代码: {dt.m_strInstrumentID}, 市场类型: {dt.m_strExchangeID}, 证券名称: {dt.m_strInstrumentName}, 持仓量: {dt.m_nVolume}, 可用数量: {dt.m_nCanUseVolume}',
		f'成本价: {dt.m_dOpenPrice:.2f}, 市值: {dt.m_dInstrumentValue:.2f}, 持仓成本: {dt.m_dPositionCost:.2f}, 盈亏: {dt.m_dPositionProfit:.2f}')


	accounts = get_trade_detail_data('8000000213', 'stock', 'account')
	for dt in accounts:
		print(f'总资产: {dt.m_dBalance:.2f}, 净资产: {dt.m_dAssureAsset:.2f}, 总市值: {dt.m_dInstrumentValue:.2f}', 
		f'总负债: {dt.m_dTotalDebit:.2f}, 可用金额: {dt.m_dAvailable:.2f}, 盈亏: {dt.m_dPositionProfit:.2f}')

	return orders, deals, positions, accounts

```

#### #使用快速交易参数委托

本例展示如何使用快速交易参数(quickTrade)立刻进行委托。

```python
#coding:gbk

def after_init(C):
	#account变量是模型交易界面 添加策略时选择的资金账号 不需要手动填写
	#快速交易参数(quickTrade )填2 passorder函数执行后立刻下单 不会等待k线走完再委托。 可以在after_init函数 run_time函数注册的回调函数里进行委托 
	msg = f"投资备注字符串 用来区分不同委托"
	passorder(23, 1101, account, '600000.SH', 5, -1, 200, '测试下单', 2, msg, C)

```

#### #调整至目标持仓

本示例由于演示如何调仓。

```python
#encoding:gbk

'''
调仓到指定篮子
'''

import pandas as pd
import numpy as np
import time
from datetime import timedelta,datetime

#自定义类 用来保存状态 
class a():pass
A=a()
A.waiting_dict =  {}
A.all_order_ref_dict = {}
#撤单间隔 单位秒 超过间隔未成交的委托撤回重报
A.withdraw_secs = 30
#定义策略开始结束时间 在两者间时进行下单判断 其他时间跳过
A.start_time = '093000'
A.end_time = '150000'

def init(C):
	'''读取目标仓位 字典格式 品种代码:持仓股数, 可以读本地文件/数据库，当前在代码里写死'''
	A.final_dict = {"600000.SH" :10000, '000001.SZ' : 20000}
	'''设置交易账号 acount accountType是界面上选的账号 账号类型'''
	A.acct = account
	A.acct_type = accountType
	#定时器 定时触发指定函数
	C.run_time("f","1nSecond","2019-10-14 13:20:00","SH")


def f(C):
	'''定义定时触发的函数 入参是ContextInfo对象'''
	#记录本次调用时间戳
	t0 = time.time()
	final_dict=A.final_dict
	#本次运行时间字符串
	now = datetime.now()
	now_timestr = now.strftime("%H%M%S")
	#跳过非交易时间
	if now_timestr < A.start_time or now_timestr > A.end_time:
		return
	#获取账号信息
	acct = get_trade_detail_data(A.acct, A.acct_type, 'account')
	if len(acct) == 0:
		print(A.acct, '账号未登录 停止委托')
		return
	acct = acct[0]
	#获取可用资金
	available_cash = acct.m_dAvailable
	print(now, '可用资金', available_cash)
	#获取持仓信息
	position_list = get_trade_detail_data(A.acct, A.acct_type, 'position')
	#持仓数据 组合为字典
	position_dict = {i.m_strInstrumentID + '.' + i.m_strExchangeID : int(i.m_nVolume) for i in position_list}
	position_dict_available = {i.m_strInstrumentID + '.' + i.m_strExchangeID : int(i.m_nCanUseVolume) for i in position_list}
	#未持有的品种填充持股数0
	not_in_position_stock_dict = {i : 0 for i in final_dict if i not in position_dict}
	position_dict.update(not_in_position_stock_dict)
	#print(position_dict)
	stock_list = list(position_dict.keys())
	# print(stock_list)
	#获取全推行情
	full_tick = C.get_full_tick(stock_list)
	#print('fulltick', full_tick)
	#更新持仓状态记录
	refresh_waiting_dict(C)
	#撤超时委托
	order_list = get_trade_detail_data(A.acct, 'stock', 'order')
	if '091500'<= now_timestr <= '093000':#指定的范围內不撤单
		pass
	else:
		for order in order_list:
			#非本策略 本次运行记录的委托 不撤
			if order.m_strRemark not in A.all_order_ref_dict:
				continue
			#委托后 时间不到撤单等待时间的 不撤
			if time.time() - A.all_order_ref_dict[order.m_strRemark] < A.withdraw_secs:
				continue
			#对所有可撤状态的委托 撤单
			if order.m_nOrderStatus in [48,49,50,51,52,55,86,255]:
				print(f"超时撤单 停止等待 {order.m_strRemark}")
				cancel(order.m_strOrderSysID,A.acct,'stock',C)
	#下单判断
	for stock in position_dict:
		#有未查到的委托的品种 跳过下单 防止超单
		if stock in A.waiting_dict:
			print(f"{stock} 未查到或存在未撤回委托 {A.waiting_dict[stock]} 暂停后续报单")
			continue
		if stock in position_dict.keys():
			#print(position_dict[stock],target_vol,'1111')
			#到达目标数量的品种 停止委托
			target_vol = final_dict[stock] if stock in final_dict else 0
			if int(abs(position_dict[stock] - target_vol)) == 0:
				print(stock, C.get_stock_name(stock), '与目标一致')
				continue
			#与目标数量差值小于100股的品种 停止委托
			if abs(position_dict[stock] - target_vol) < 100:
				print(f"{stock} {C.get_stock_name(stock)} 目标持仓{target_vol} 当前持仓{position_dict[stock]} 差额小于100 停止委托")
				continue
			#持仓大于目标持仓 卖出
			if position_dict[stock]>target_vol:
				vol = int((position_dict[stock] - target_vol)/100)*100
				if stock not in position_dict_available:
					continue
				vol = min(vol, position_dict_available[stock])
				#获取买一价
				print(stock,'应该卖出')
				buy_one_price = full_tick[stock]['bidPrice'][0]
				#买一价无效时 跳过委托
				if not buy_one_price > 0:
					print(f"{stock} {C.get_stock_name(stock)} 取到的价格{buy_one_price}无效，跳过此次推送")
					continue
				print(f"{stock} {C.get_stock_name(stock)} 目标股数{target_vol} 当前股数{position_dict[stock]}")
				msg = f"{now.strftime('%Y%m%d%H%M%S')}_{stock}_sell_{vol}股"
				print(msg)
				#对手价卖出
				passorder(24,1101,A.acct,stock,14,-1,vol,'调仓策略',2,msg,C)
				A.waiting_dict[stock] = msg
				A.all_order_ref_dict[msg] = time.time()
			#持仓小于目标持仓 买入
			if position_dict[stock]<target_vol:
				vol = int((target_vol-position_dict[stock])/100)*100
				#获取卖一价
				sell_one_price = full_tick[stock]['askPrice'][0]
				#卖一价无效时 跳过委托
				if not sell_one_price > 0:
					print(f"{stock} {C.get_stock_name(stock)} 取到的价格{sell_one_price}无效，跳过此次推送")
					continue
				target_value = sell_one_price * vol
				if target_value > available_cash:
					print(f"{stock} 目标市值{target_value} 大于 可用资金{available_cash} 跳过委托")
					continue
				print(f"{stock} {C.get_stock_name(stock)} 目标股数{target_vol} 当前股数{position_dict[stock]}")
				msg = f"{now.strftime('%Y%m%d%H%M%S')}_{stock}_buy_{vol}股"
				print(msg)
				#对手价买入
				passorder(23,1101,A.acct,stock,14,-1,vol,'调仓策略',2,msg,C)
				A.waiting_dict[stock] = msg
				A.all_order_ref_dict[msg] = time.time()
				available_cash -= target_value
	#打印函数运行耗时 定时器间隔应大于该值
	print(f"下单判断函数运行完成 耗时{time.time() - t0}秒")


def refresh_waiting_dict(C):
	"""更新委托状态 入参为ContextInfo对象"""
	#获取委托信息
	order_list = get_trade_detail_data(A.acct,A.acct_type,'order')
	#取出委托对象的 投资备注 : 委托状态
	ref_dict = {i.m_strRemark : int(i.m_nOrderStatus) for i in order_list}
	del_list = []
	for stock in A.waiting_dict:
		if A.waiting_dict[stock] in ref_dict and ref_dict[A.waiting_dict[stock]] in [56, 53, 54]:
			#查到对应投资备注 且状态为成交 / 已撤 / 部撤， 从等待字典中删除
			print(f'查到投资备注 {A.waiting_dict[stock]}，的委托 状态{ref_dict[A.waiting_dict[stock]]} (56已成 53部撤 54已撤)从等待等待字典中删除')
			del_list.append(stock)
		if A.waiting_dict[stock] in ref_dict and ref_dict[A.waiting_dict[stock]] == 57:
			#委托状态是废单的 也停止等待 从等待字典中删除 
			print(f"投资备注为{A.waiting_dict[stock]}的委托状态为废单 停止等待")
			del_list.append(stock)
	for stock in del_list:
		del A.waiting_dict[stock]

```

#### #获取融资融券账户可融资买入标的

```python
#coding:gbk
def init(C):
	
	r = get_assure_contract('123456789')
	if len(r) == 0:
		print('未取到担保明细')
	else:
		finable = [o.m_strInstrumentID+'.'+o.m_strExchangeID for o in r if o.m_eFinStatus==48]
		print('可融资买入标的:', finable)

```

#### #获取两融账号信息示例

```python
#coding:gbk

def init(C):
	account_str = '11800028'
	credit_account = query_credit_account(account_str, 1234, C)

def credit_account_callback(C,seq,result):
	print('可买担保品资金', result.m_dAssureEnbuyBalance)

```

#### #直接还款示例

该示例演示使用python进行融资融券账户的还款操作。

```python
#coding:gbk  


def init(ContextInfo):
	# 用passorder函数进行融资融券账号的直接还款操作

	money = 10000  #还款金额
	#account='123456'
	s = '000001.SZ'  # 代码填任意股票，占位用
	passorder(32, 1101, account, s, 5, 0, money, 2, ContextInfo)
	# passorder(75, 1101, account, s, 5, 0, money, 2, ContextInfo) 专项直接还款

```

###### #交易数据查询示例

```python
#coding:gbk


def to_dict(obj):
	attr_dict = {}
	for attr in dir(obj):
		try:
			if attr[:2] == 'm_':
				attr_dict[attr] = getattr(obj, attr)
		except:
			pass
	return attr_dict


def init(C):
	pass
	#orders, deals, positions, accounts = query_info(C)


def handlebar(C):
	if not C.is_last_bar():
		return
	orders, deals, positions, accounts = query_info(C)


def query_info(C):
	orders = get_trade_detail_data('8000000213', 'stock', 'order')
	for o in orders:
		print(f'股票代码: {o.m_strInstrumentID}, 市场类型: {o.m_strExchangeID}, 证券名称: {o.m_strInstrumentName}, 买卖方向: {o.m_nOffsetFlag}',
		f'委托数量: {o.m_nVolumeTotalOriginal}, 成交均价: {o.m_dTradedPrice}, 成交数量: {o.m_nVolumeTraded}, 成交金额:{o.m_dTradeAmount}')


	deals = get_trade_detail_data('8000000213', 'stock', 'deal')
	for dt in deals:
		print(f'股票代码: {dt.m_strInstrumentID}, 市场类型: {dt.m_strExchangeID}, 证券名称: {dt.m_strInstrumentName}, 买卖方向: {dt.m_nOffsetFlag}', 
		f'成交价格: {dt.m_dPrice}, 成交数量: {dt.m_nVolume}, 成交金额: {dt.m_dTradeAmount}')

	positions = get_trade_detail_data('8000000213', 'stock', 'position')
	for dt in positions:
		print(f'股票代码: {dt.m_strInstrumentID}, 市场类型: {dt.m_strExchangeID}, 证券名称: {dt.m_strInstrumentName}, 持仓量: {dt.m_nVolume}, 可用数量: {dt.m_nCanUseVolume}',
		f'成本价: {dt.m_dOpenPrice:.2f}, 市值: {dt.m_dInstrumentValue:.2f}, 持仓成本: {dt.m_dPositionCost:.2f}, 盈亏: {dt.m_dPositionProfit:.2f}')


	accounts = get_trade_detail_data('8000000213', 'stock', 'account')
	for dt in accounts:
		print(f'总资产: {dt.m_dBalance:.2f}, 净资产: {dt.m_dAssureAsset:.2f}, 总市值: {dt.m_dInstrumentValue:.2f}', 
		f'总负债: {dt.m_dTotalDebit:.2f}, 可用金额: {dt.m_dAvailable:.2f}, 盈亏: {dt.m_dPositionProfit:.2f}')

	return orders, deals, positions, accounts

```



---

### #数据下载

**来源**: [https://dict.thinktrader.net/innerApi/data_function.html](https://dict.thinktrader.net/innerApi/data_function.html)



##### #数据下载

###### #download_history_data - 下载指定合约代码指定周期对应时间范围的行情数据

提示

QMT提供的行情数据中，基础周期包含 tick 1m 5m 1d，这些是实际用于存储的周期 其他周期为合成周期，以基础周期合成得到

合成周期

获取合成周期时

如果同时用到基础周期和合成周期，只需要下载基础周期,例如同时使用5m和15m，因为15m也是由5m合成，所以只需要下载一次5m的数据即可

原型

```python
download_history_data(stockcode,period,startTime,endTime)

```

释义

下载指定合约代码指定周期对应时间范围的行情数据

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | 股票代码，格式为'stkcode.market'，例如 '600000.SH' |
| period | string | K线周期类型，包括:'tick'：分笔线'1d'：日线'1m'：分钟线'5m'：5分钟线 |
| startTime | string | 起始时间，格式为 "20200101" 或 "20200101093000"，可以为空 |
| endTime | string | 结束时间，格式为 "20200101" 或 "20200101093000"，可以为空 |
| incrementally | bool | 默认为None是否从本地最后一条数据往后增量下载，部分版本客户端可能不支持此参数 |

返回值

none

示例

```python
#### coding:gbk
def init(C):
	download_history_data("000001.SZ","1d","20230101","") # 下载000001.SZ,从20230101至今的日线数据
    download_history_data("000001.SZ","1d","20230101","",incrementally=True) # 下载000001.SZ,从20230101至今的日线数据,增量下载

def handlebar(C):
    return

```

界面端进行数据下载还可参考:

提示

【攻略】K线/财务数据下载方式 https://www.xuntou.net/forum.php?mod=viewthread&tid=1354&user_code=7zqjlm 来自: 迅投QMT社区

##### #获取行情数据

该目录下的函数用于获取实时行情,历史行情

###### #ContextInfo.get_market_data_ex - 获取行情数据

注意

原型

```python
ContextInfo.get_market_data_ex(
    fields=[], 
    stock_code=[], 
    period='follow', 
    start_time='', 
    end_time='', 
    count=-1, 
    dividend_type='follow', 
    fill_data=True, 
    subscribe=True)

```

释义

获取实时行情与历史行情数据

参数

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| field | list | 数据字段，详情见下方field字段表 |
| stock_list | list | 合约代码列表 |
| period | str | 数据周期，可选字段为:"tick""1m"：1分钟线"5m"：5分钟线；"15m"：15分钟线；"30m"：30分钟线"1h"小时线"1d"：日线"1w"：周线"1mon"：月线"1q"：季线"1hy"：半年线"1y"：年线'l2quote'：Level2行情快照'l2quoteaux'：Level2行情快照补充'l2order'：Level2逐笔委托'l2transaction'：Level2逐笔成交'l2transactioncount'：Level2大单统计'l2orderqueue'：Level2委买委卖队列 |
| start_time | str | 数据起始时间，格式为 %Y%m%d 或 %Y%m%d%H%M%S，填""为获取历史最早一天 |
| end_time | str | 数据结束时间，格式为 %Y%m%d 或 %Y%m%d%H%M%S ，填""为截止到最新一天 |
| count | int | 数据个数 |
| dividend_type | str | 除权方式,可选值为'none'：不复权'front':前复权'back':后复权'front_ratio': 等比前复权'back_ratio': 等比后复权 |
| fill_data | bool | 是否填充数据 |
| subscribe | bool | 订阅数据开关，默认为True，设置为False时不做数据订阅，只读取本地已有数据。 |

| field | 数据类型 | 含义 |
| --- | --- | --- |
| time | int | 时间 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| close | float | 收盘价 |
| volume | float | 成交量 |
| amount | float | 成交额 |
| settle | float | 今结算 |
| openInterest | float | 持仓量 |
| preClose | float | 前收盘价 |
| suspendFlag | int | 停牌1停牌，0 不停牌 |

| field | 数据类型 | 含义 |
| --- | --- | --- |
| time | int | 时间 |
| lastPrice | float | 最新价 |
| lastClose | float | 前收盘价 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| close | float | 收盘价 |
| volume | float | 成交量 |
| amount | float | 成交额 |
| settle | float | 今结算 |
| openInterest | float | 持仓量 |
| stockStatus | int | 停牌1停牌，0 不停牌 |

返回值

示例

```python
#### coding:gbk
import pandas as pd
import numpy as np

def init(C):	
	C.stock_list = ["000001.SZ","600519.SH", "510050.SH"]# 指定获取的标的
	C.start_time = "20230901"# 指定获取数据的开始时间
	C.end_time = "20231101"# 指定获取数据的结束时间
	
def handlebar(C):
	# 获取多只股票，多个字段，一条数据
	data1 = C.get_market_data_ex([],C.stock_list, period = "1d",count = 1)
	# 获取多只股票，多个字段，指定时间数据
	data2 = C.get_market_data_ex([],C.stock_list, period = "1d", start_time = C.start_time, end_time = C.end_time)
	# 获取多只股票，多个字段，指定时间15m数据
	data3 = C.get_market_data_ex([],C.stock_list, period = "15m", start_time = C.start_time, end_time = C.end_time)
	# 获取多只股票，指定字段，指定时间15m数据
	data4 = C.get_market_data_ex(["close","open"],C.stock_list, period = "15m", start_time = C.start_time, end_time = C.end_time)
	# 获取多只股票，历史tick
	tick = C.get_market_data_ex([],C.stock_list, period = "tick", start_time = C.start_time, end_time = C.end_time)
	# 获取期货5档盘口tick
	future_lv2_quote = C.get_market_data_ex([],["rb2405.SF","ec2404.INE"], period = "l2quote", count = 1)
	print(data1)
	print(data2["000001.SZ"].tail())
	print(data3)
	print(data4["000001.SZ"])
	print(data4["000001.SZ"].to_csv("your_path")) # 导出文件为csv格式，路径填本机路径
	print(tick["000001.SZ"])
	print(future_lv2_quote)


```

```python
{'000001.SZ':                 amount  close   high    low   open  openInterest  preClose  \
stime                                                                        
20231106  1.069207e+09  10.69  10.69  10.51  10.51            15     10.48   

          settelementPrice     stime  suspendFlag           time  \
stime                                                              
20231106               0.0  20231106            0  1699200000000   

                 timeEx   volume  
stime                             
20231106  1699027200000  1007062  , '600519.SH':                 amount   close     high      low    open  openInterest  \
stime                                                                    
20231106  4.624102e+09  1812.0  1823.79  1801.12  1820.0            15   

          preClose  settelementPrice     stime  suspendFlag           time  \
stime                                                                        
20231106   1811.24               0.0  20231106            0  1699200000000   

                 timeEx  volume  
stime                            
20231106  1699027200000   25524  , '510050.SH':                 amount  close   high    low   open  openInterest  preClose  \
stime                                                                        
20231106  1.442478e+09  2.533  2.538  2.521  2.528            15     2.513   

          settelementPrice     stime  suspendFlag           time  \
stime                                                              
20231106               0.0  20231106            0  1699200000000   

                 timeEx   volume  
stime                             
20231106  1699027200000  5701929  }


```

```python
start trading mode
                amount  close   high    low   open  openInterest  preClose  \
stime                                                                        
20231026  6.219153e+08  10.41  10.42  10.30  10.31            15     10.38   
20231027  9.575875e+08  10.45  10.48  10.33  10.38            15     10.41   
20231030  8.376460e+08  10.45  10.47  10.35  10.40            15     10.45   
20231031  6.822121e+08  10.46  10.49  10.41  10.43            15     10.45   
20231101  5.952119e+08  10.48  10.56  10.45  10.55            15     10.46   

          settelementPrice     stime  suspendFlag           time  \
stime                                                              
20231026               0.0  20231026            0  1698249600000   
20231027               0.0  20231027            0  1698336000000   
20231030               0.0  20231030            0  1698595200000   
20231031               0.0  20231031            0  1698681600000   
20231101               0.0  20231101            0  1698768000000   

                 timeEx  volume  
stime                            
20231026  1698249600000  599991  
20231027  1698336000000  919771  
20231030  1698422400000  805690  
20231031  1698681600000  652855  
20231101  1698768000000  567300  



```

```python
{'000001.SZ':                      amount  close   high    low   open  openInterest  \
stime                                                                   
20230901094500  256631786.0  11.23  11.27  11.19  11.19            13   
20230901100000  270922833.0  11.30  11.33  11.22  11.23            13   
20230901101500  190921704.0  11.32  11.36  11.28  11.30            13   
20230901103000   59530776.0  11.30  11.33  11.30  11.32            13   
20230901104500   57256669.0  11.27  11.32  11.27  11.30            13   
20230901110000   35739890.0  11.28  11.29  11.27  11.27            13   
20230901111500   40112824.0  11.29  11.30  11.27  11.28            13   
20230901113000   24980938.0  11.28  11.30  11.28  11.28            14   
20230901131500   42630572.0  11.29  11.30  11.26  11.28            13   
20230901133000   43658143.0  11.30  11.30  11.28  11.28            13   
20230901134500   33450593.0  11.30  11.31  11.29  11.29            13   
20230901140000   39494932.0  11.31  11.32  11.29  11.30            13   
20230901141500   28540497.0  11.32  11.32  11.30  11.31            13   
20230901143000   31170658.0  11.31  11.32  11.30  11.31            13   
20230901144500   55364705.0  11.33  11.33  11.30  11.32            13   
20230901150000   74761487.0  11.32  11.33  11.31  11.33            15   
20230904094500  264462660.0  11.37  11.44  11.33  11.35            13   
20230904100000   89434084.0  11.43  11.43  11.38  11.39            13   
20230904101500  303899475.0  11.52  11.54  11.42  11.42            13   
20230904103000  156355941.0  11.55  11.57  11.51  11.51            13   
20230904104500  131367939.0  11.57  11.59  11.54  11.54            13   
20230904110000   60893212.0  11.51  11.58  11.51  11.57            13   
20230904111500   45301291.0  11.52  11.54  11.50  11.51            13   
20230904113000   37961736.0  11.53  11.55  11.51  11.51            14   
20230904131500   54826515.0  11.51  11.54  11.50  11.53            13   
20230904133000   29181919.0  11.49  11.52  11.49  11.51            13   
20230904134500   48705360.0  11.54  11.54  11.49  11.49            13   
20230904140000   27630478.0  11.52  11.54  11.51  11.53            13   
20230904141500   53674534.0  11.55  11.55  11.51  11.51            13   
20230904143000   74580200.0  11.55  11.56  11.52  11.55            13   
...                     ...    ...    ...    ...    ...           ...   
20231031101500   66928717.0  10.47  10.49  10.46  10.46            13   
20231031103000   59968110.0  10.43  10.47  10.42  10.47            13   
20231031104500   29468162.0  10.44  10.45  10.43  10.43            13   
20231031110000   41740180.0  10.42  10.45  10.41  10.44            13   
20231031111500   23850386.0  10.43  10.44  10.41  10.41            13   
20231031113000   15720754.0  10.43  10.44  10.41  10.43            14   
20231031131500   19565770.0  10.42  10.44  10.41  10.43            13   
20231031133000   25909764.0  10.43  10.44  10.42  10.42            13   
20231031134500   50245377.0  10.48  10.48  10.43  10.44            13   
20231031140000   26350603.0  10.46  10.47  10.45  10.47            13   
20231031141500   29817729.0  10.43  10.47  10.43  10.46            13   
20231031143000   29443776.0  10.46  10.46  10.43  10.44            13   
20231031144500   38926705.0  10.47  10.47  10.45  10.46            13   
20231031150000   46102220.0  10.46  10.47  10.46  10.47            15   
20231101094500  181998786.0  10.51  10.56  10.47  10.55            13   
20231101100000   47574956.0  10.48  10.52  10.47  10.51            13   
20231101101500   40928598.0  10.46  10.49  10.45  10.47            13   
20231101103000   30794577.0  10.47  10.48  10.46  10.47            13   
20231101104500   31446271.0  10.48  10.49  10.46  10.47            13   
20231101110000   19346221.0  10.48  10.49  10.46  10.48            13   
20231101111500   21174912.0  10.46  10.48  10.46  10.47            13   
20231101113000   18796238.0  10.47  10.49  10.46  10.47            14   
20231101131500   18635626.0  10.47  10.48  10.46  10.47            13   
20231101133000   23641977.0  10.48  10.49  10.46  10.48            13   
20231101134500   22585426.0  10.48  10.49  10.46  10.47            13   
20231101140000   15249542.0  10.48  10.48  10.47  10.48            13   
20231101141500   31163791.0  10.49  10.50  10.47  10.48            13   
20231101143000   20785467.0  10.49  10.50  10.48  10.50            13   
20231101144500   39182764.0  10.49  10.51  10.48  10.49            13   
20231101150000   31906726.0  10.48  10.50  10.48  10.49            15   


```

```python
                close   open
stime                       
20230901094500  11.23  11.19
20230901100000  11.30  11.23
20230901101500  11.32  11.30
20230901103000  11.30  11.32
20230901104500  11.27  11.30
20230901110000  11.28  11.27
20230901111500  11.29  11.28
20230901113000  11.28  11.28
20230901131500  11.29  11.28
20230901133000  11.30  11.28
20230901134500  11.30  11.29
20230901140000  11.31  11.30
20230901141500  11.32  11.31
20230901143000  11.31  11.31
20230901144500  11.33  11.32
20230901150000  11.32  11.33
20230904094500  11.37  11.35
20230904100000  11.43  11.39
20230904101500  11.52  11.42
20230904103000  11.55  11.51
20230904104500  11.57  11.54
20230904110000  11.51  11.57
20230904111500  11.52  11.51
20230904113000  11.53  11.51
20230904131500  11.51  11.53
20230904133000  11.49  11.51
20230904134500  11.54  11.49
20230904140000  11.52  11.53
20230904141500  11.55  11.51
20230904143000  11.55  11.55
...               ...    ...
20231031101500  10.47  10.46
20231031103000  10.43  10.47
20231031104500  10.44  10.43
20231031110000  10.42  10.44
20231031111500  10.43  10.41
20231031113000  10.43  10.43
20231031131500  10.42  10.43
20231031133000  10.43  10.42
20231031134500  10.48  10.44
20231031140000  10.46  10.47
20231031141500  10.43  10.46
20231031143000  10.46  10.44
20231031144500  10.47  10.46
20231031150000  10.46  10.47
20231101094500  10.51  10.55
20231101100000  10.48  10.51
20231101101500  10.46  10.47
20231101103000  10.47  10.47
20231101104500  10.48  10.47
20231101110000  10.48  10.48
20231101111500  10.46  10.47
20231101113000  10.47  10.47
20231101131500  10.47  10.47
20231101133000  10.48  10.48
20231101134500  10.48  10.47
20231101140000  10.48  10.48
20231101141500  10.49  10.48
20231101143000  10.49  10.50
20231101144500  10.49  10.49
20231101150000  10.48  10.49

[608 rows x 2 columns]

```

```python
                         amount                            askPrice  \
stime                                                                 
20230926145924.000  489291360.0         [11.17, 0.0, 0.0, 0.0, 0.0]   
20230926145933.000  489291360.0         [11.17, 0.0, 0.0, 0.0, 0.0]   
20230926145942.000  489291360.0         [11.17, 0.0, 0.0, 0.0, 0.0]   
20230926145951.000  489291360.0         [11.17, 0.0, 0.0, 0.0, 0.0]   
20230926150000.000  497885810.0  [11.17, 11.18, 11.19, 11.2, 11.21]   

                                           askVol  \
stime                                               
20230926145924.000          [2939, 1185, 0, 0, 0]   
20230926145933.000          [3027, 1205, 0, 0, 0]   
20230926145942.000          [3101, 1245, 0, 0, 0]   
20230926145951.000          [3161, 1464, 0, 0, 0]   
20230926150000.000  [2186, 4731, 4938, 6490, 915]   

                                               bidPrice  \
stime                                                     
20230926145924.000          [11.17, 0.0, 0.0, 0.0, 0.0]   
20230926145933.000          [11.17, 0.0, 0.0, 0.0, 0.0]   
20230926145942.000          [11.17, 0.0, 0.0, 0.0, 0.0]   
20230926145951.000          [11.17, 0.0, 0.0, 0.0, 0.0]   
20230926150000.000  [11.16, 11.15, 11.14, 11.13, 11.12]   

                                            bidVol   high  lastClose  \
stime                                                                  
20230926145924.000              [2939, 0, 0, 0, 0]  11.26      11.22   
20230926145933.000              [3027, 0, 0, 0, 0]  11.26      11.22   
20230926145942.000              [3101, 0, 0, 0, 0]  11.26      11.22   
20230926145951.000              [3161, 0, 0, 0, 0]  11.26      11.22   
20230926150000.000  [972, 6267, 5148, 8127, 11268]  11.26      11.22   

                    lastPrice  lastSettlementPrice    low   open  openInt  \
stime                                                                       
20230926145924.000      11.16                  0.0  11.14  11.22       18   
20230926145933.000      11.16                  0.0  11.14  11.22       18   
20230926145942.000      11.16                  0.0  11.14  11.22       18   
20230926145951.000      11.16                  0.0  11.14  11.22       18   
20230926150000.000      11.16                  0.0  11.14  11.22       15   

                    pvolume  settlementPrice               stime  stockStatus  \
stime                                                                           
20230926145924.000        0              0.0  20230926145924.000            0   
20230926145933.000        0              0.0  20230926145933.000            0   
20230926145942.000        0              0.0  20230926145942.000            0   
20230926145951.000        0              0.0  20230926145951.000            0   
20230926150000.000        0              0.0  20230926150000.000            0   

                             time  transactionNum  volume  
stime                                                      
20230926145924.000  1695711564000           42312  437279  
20230926145933.000  1695711573000           42312  437279  
20230926145942.000  1695711582000           42312  437279  
20230926145951.000  1695711591000           42312  437279  
20230926150000.000  1695711600000           42523  444980 

```

```python

{'rb2405.SF':                                                              askPrice  \
stime                                                                   
20240116103424.000  [3889.0, 3890.0, 3891.0, 3892.0, 3893.0, 0.0, ...   

                                                             bidPrice  
stime                                                                  
20240116103424.000  [3888.0, 3887.0, 3886.0, 3885.0, 3884.0, 0.0, ...  , 'ec2404.INE':                                                              askPrice  \
stime                                                                   
20240116103423.500  [2068.0, 2068.8, 2069.1, 2069.2000000000003, 2...   

                                                             bidPrice  
stime                                                                  
20240116103423.500  [2067.8, 2066.0, 2065.0, 2064.2000000000003, 2...  }
{'rb2405.SF':                                                              askPrice  \
stime                                                                   
20240116103426.500  [3889.0, 3890.0, 3891.0, 3892.0, 3893.0, 0.0, ...   

                                                             bidPrice  
stime                                                                  
20240116103426.500  [3888.0, 3887.0, 3886.0, 3885.0, 3884.0, 0.0, ...  , 'ec2404.INE':                                                              askPrice  \
stime                                                                   
20240116103426.500  [2068.0, 2068.8, 2069.1, 2069.2000000000003, 2...   

                                                             bidPrice  
stime                                                                  
20240116103426.500  [2066.0, 2065.0, 2064.2000000000003, 2064.1, 2...  }


```

###### #ContextInfo.get_full_tick - 获取全推数据

提示

不能用于回测 只能取最新的分笔，不能取历史分笔

原型

```python
ContextInfo.get_full_tick(stock_code=[])

```

释义

获取最新分笔数据

参数

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| stock_code | list[str] | 合约代码列表，如['600000.SH','600036.SH']，不指定时为当前主图合约。 |

返回值根据stock_code返回一个dict，该字典的key值是股票代码，其值仍然是一个dict，在该dict中存放股票代码对应的最新的数据。该字典数据key值参考tick字段在新窗口打开

示例

```python
#### coding:gbk
import pandas as pd
import numpy as np

def init(C):
	C.stock_list = ["000001.SZ","600519.SH", "510050.SH"]
	
def handlebar(C):
	tick = C.get_full_tick(C.stock_list)
	print(tick["510050.SH"])

```

```python
{'timetag': '20231106 15:00:04', 'lastPrice': 2.533, 'open': 2.528, 'high': 2.5380000000000003, 'low': 2.521, 'lastClose': 2.513, 'amount': 1442588037.0, 'volume': 5701929, 'pvolume': 5701929, 'stockStatus': 5, 'openInt': 15, 'settlementPrice': 0.0, 'lastSettlementPrice': 0.0, 'askPrice': [2.533, 2.5340000000000003, 2.535, 2.536, 2.537], 'bidPrice': [2.532, 2.531, 2.5300000000000002, 2.529, 2.528], 'askVol': [2615, 19753, 24334, 16932, 35835], 'bidVol': [5662, 24808, 11876, 11472, 14966]}

```

###### #ContextInfo.subscribe_quote - 订阅行情数据

提示

该函数属于订阅函数，非VIP用户限制订阅数量

VIP用户支持全推市场指定周期K线

VIP用户权限请参考vip-行情用户优势对比

原型

```python
ContextInfo.subscribe_quote(
    stock_code,
    period='follow',
    dividend_type='follow',
    result_type='',
    callback=None)

```

释义

订阅行情数据,关于订阅机制请参考运行机制对比在新窗口打开

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | 股票代码，'stkcode.market'，如'600000.SH' |
| period | string | K线周期类型 |
| dividend_type | string | 除权方式,可选值为'none'：不复权'front':前复权'back':后复权'front_ratio': 等比前复权'back_ratio': 等比后复权注意：分笔周期返回数据均为不复权 |
| result_type | string | 返回数据格式,可选范围：<br>'DataFrame'或''（默认）：返回{code:data}，data为pd.DataFrame数据集，index为字符串格式的时间序列，columns为数据字段<br>'dict'：返回{code:{k1:v1,k2:v2,...}}，k为数据字段名，v为字段值<br>'list'：返回{code:{k1:[v1],k2:[v2],...}}，k为数据字段名，v为字段值 |
| callback | function | 指定推送行情的回调函数 |

返回值

int：订阅号，用于反订阅

示例

```python
#### conding = gbk
def call_back(data):
	print(data)
	
def init(C):
	C.subID = C.subscribe_quote("000001.SZ","1d", callback = call_back)
def handlebar(C):
	print("============================")
	print("C.subID: ",C.subID)
	

```

```python
{'000001.SZ':                amount  close   high    low   open  openInterest  preClose  \
stime                                                                       
20231107  254505920.0   10.6  10.66  10.58  10.66            13     10.69   

          settelementPrice     stime  suspendFlag           time  \
stime                                                              
20231107               0.0  20231107            0  1699286400000   

                 timeEx  volume  
stime                            
20231107  1699286400000  239704  }
============================
C.subID:  11

```

###### #ContextInfo.subscribe_whole_quote - 订阅全推数据

提示

```python
ContextInfo.subscribe_whole_quote(code_list,callback=None)

```

释义

订阅全推数据，全推数据只有分笔周期，每次增量推送数据有变化的品种

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| code_list | list[str,...] | 市场代码列表/品种代码列表,如 ['SH','SZ'] 或 ['600000.SH', '000001.SZ'] |
| callback | function | 数据推送回调 |

返回值int，订阅号，可用ContextInfo.unsubscribe_quote做反订阅

```python
#### conding = gbk
def call_back(data):
	print(data)
	
def init(C):
	C.stock_list = ["000001.SZ","600519.SH", "510050.SH"]
	C.subID = C.subscribe_whole_quote(C.stock_list,callback=call_back)
def handlebar(C):
	print("============================")
	print("C.subID: ",C.subID)

```

```python
C.subID:  2
{'000001.SZ': {'time': 1699326201000, 'stime': '20231107110321.000', 'lastPrice': 10.620000000000001, 'amount': 310826160.0, 'volume': 292680, 'pvolume': 292680, 'openInt': 13, 'stockStatus': 3, 'lastSettlementPrice': 0.0, 'open': 10.66, 'high': 10.66, 'low': 10.58, 'settlementPrice': 0.0, 'lastClose': 10.69, 'transactionNum': 0, 'askPrice': [10.63, 10.64, 10.65, 10.66, 10.67], 'bidPrice': [10.620000000000001, 10.61, 10.6, 10.59, 10.58], 'askVol': [3284, 4654, 6762, 8346, 1431], 'bidVol': [574, 5275, 13643, 8898, 14521]}}
{'510050.SH': {'time': 1699326202000, 'stime': '20231107110322.000', 'lastPrice': 2.519, 'amount': 578313036.0, 'volume': 2294893, 'pvolume': 2294893, 'openInt': 13, 'stockStatus': 3, 'lastSettlementPrice': 0.0, 'open': 2.528, 'high': 2.528, 'low': 2.515, 'settlementPrice': 0.0, 'lastClose': 2.533, 'transactionNum': 0, 'askPrice': [2.519, 2.52, 2.521, 2.5220000000000002, 2.523], 'bidPrice': [2.5180000000000002, 2.517, 2.516, 2.515, 2.5140000000000002], 'askVol': [15233, 71470, 59978, 30042, 17226], 'bidVol': [34168, 57565, 82326, 59915, 23790]}}
{'600519.SH': {'time': 1699326203000, 'stime': '20231107110323.000', 'lastPrice': 1790.9, 'amount': 1714097021.0, 'volume': 9547, 'pvolume': 9547, 'openInt': 13, 'stockStatus': 3, 'lastSettlementPrice': 0.0, 'open': 1805.0, 'high': 1810.0, 'low': 1789.0, 'settlementPrice': 0.0, 'lastClose': 1812.0, 'transactionNum': 0, 'askPrice': [1790.9, 1791.0, 1791.4, 1791.5, 1791.58], 'bidPrice': [1790.3400000000001, 1790.33, 1790.23, 1790.18, 1790.17], 'askVol': [1, 11, 1, 3, 2], 'bidVol': [3, 1, 1, 1, 1]}}
============================
C.subID:  2
{'000001.SZ': {'time': 1699326204000, 'stime': '20231107110324.000', 'lastPrice': 10.63, 'amount': 310842090.0, 'volume': 292695, 'pvolume': 292695, 'openInt': 13, 'stockStatus': 3, 'lastSettlementPrice': 0.0, 'open': 10.66, 'high': 10.66, 'low': 10.58, 'settlementPrice': 0.0, 'lastClose': 10.69, 'transactionNum': 0, 'askPrice': [10.63, 10.64, 10.65, 10.66, 10.67], 'bidPrice': [10.620000000000001, 10.61, 10.6, 10.59, 10.58], 'askVol': [3279, 4654, 6762, 8346, 1431], 'bidVol': [579, 5275, 13628, 8898, 14521]}}
{'510050.SH': {'time': 1699326205000, 'stime': '20231107110325.000', 'lastPrice': 2.519, 'amount': 578313036.0, 'volume': 2294893, 'pvolume': 2294893, 'openInt': 13, 'stockStatus': 3, 'lastSettlementPrice': 0.0, 'open': 2.528, 'high': 2.528, 'low': 2.515, 'settlementPrice': 0.0, 'lastClose': 2.533, 'transactionNum': 0, 'askPrice': [2.519, 2.52, 2.521, 2.5220000000000002, 2.523], 'bidPrice': [2.5180000000000002, 2.517, 2.516, 2.515, 2.5140000000000002], 'askVol': [15243, 71470, 59778, 29042, 20670], 'bidVol': [34668, 62360, 81475, 59866, 24894]}}
{'600519.SH': {'time': 1699326206000, 'stime': '20231107110326.000', 'lastPrice': 1790.3400000000001, 'amount': 1714276564.0, 'volume': 9548, 'pvolume': 9548, 'openInt': 13, 'stockStatus': 3, 'lastSettlementPrice': 0.0, 'open': 1805.0, 'high': 1810.0, 'low': 1789.0, 'settlementPrice': 0.0, 'lastClose': 1812.0, 'transactionNum': 0, 'askPrice': [1790.89, 1790.9, 1791.0, 1791.4, 1791.5], 'bidPrice': [1790.3400000000001, 1790.33, 1790.23, 1790.18, 1790.17], 'askVol': [1, 1, 11, 1, 3], 'bidVol': [2, 1, 1, 1, 1]}}


```

###### #ContextInfo.unsubscribe_quote - 反订阅行情数据

原型

```python
ContextInfo.unsubscribe_quote(subId)

```

释义

反订阅行情数据，配合ContextInfo.subscribe_quote()或ContextInfo.subscribe_whole_quote()使用

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| subId | int | 行情订阅返回的订阅号 |

示例

```python
#### conding = gbk
def call_back(data):
	print(data)
def init(C):
	C.stock_list = ["000001.SZ","600519.SH", "510050.SH"]
	C.subID = C.subscribe_whole_quote(C.stock_list,callback=call_back)

def handlebar(C):
	print("============================")
	print("C.subID: ",C.subID)
	if C.subID > 0:
		C.unsubscribe_quote(C.subID) # 取消行情订阅

```

###### #subscribe_formula - 订阅模型

原型

```python
subscribe_formula(
   formula_name,stock_code,period
   ,start_time="",end_time="",count=-1
   ,dividend_type="none"
   ,extend_param={}
   ,callback=None)

```

释义订阅vba模型运行结果，使用前要注意补充本地K线数据或分笔数据

参数

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| formula_name | str | 模型名称名 |
| stock_code | str | 模型主图代码形式如'stkcode.market'，如'000300.SH' |
| period | str | K线周期类型，可选范围：'tick':分笔线，'1d':日线，'1m':分钟线，'3m':三分钟线，'5m':5分钟线，'15m':15分钟线，'30m':30分钟线，'1h':小时线，'1w':周线，'1mon':月线，'1q':季线，'1hy':半年线，'1y':年线 |
| start_time | str | 模型运行起始时间，形如:'20200101'，默认为空视为最早 |
| end_time | str | 模型运行截止时间，形如:'20200101'，默认为空视为最新 |
| count | int | 模型运行范围为向前 count 根 bar，默认为 -1 运行所有 bar |
| dividend_type | str | 复权方式，默认为主图除权方式，可选范围：'none':不复权，'front':向前复权，'back':向后复权，'front_ratio':等比向前复权，'back_ratio':等比向后复权 |
| extend_param | dict | 模型的入参，形如 {'a': 1, '__basket': {}} |
| __basket | dict | 可选参数，组合模型的股票池权重，形如 {'600000.SH': 0.06, '000001.SZ': 0.01} |

返回值分两块，

subscribe_formula返回模型的订阅号,可用于后续反订阅，失败返回 -1

callback:

示例

```python
#encoding=gbk
def callback(data):
    print(data)

def init(ContextInfo):
    basket={
       '600000.SH':0.06,
       '000001.SZ':0.01
      }
    argsDict={'a':100,'__basket':basket}
    subID=subscribe_formula(
      '单股模型示范','000300.SH','1d',
      '20240101','20240201',-1,
      "none",
      argsDict,
      callback
   )


```

###### #unsubscribe_formula - 反订阅模型

原型

```python
unsubscribe_formula(subID)

```

释义反订阅模型

参数

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| subID | int | 模型订阅号 |

返回值

示例

```python
#encoding=gbk
def callback(data):
    print(data)

def init(ContextInfo):
    basket={
       '600000.SH':0.06,
       '000001.SZ':0.01
      }
    argsDict={'a':100,'__basket':basket}
    subID=subscribe_formula(
      '单股模型示范','000300.SH','1d',
      '20240101','20240201',-1,
      "none",
      argsDict,
      callback
   )

	unsubscribe_formula(subID)

```

###### #call_formula - 调用模型

原型

```python
call_formula(formula_name,stock_code,period,start_time="",end_time="",count=-1,dividend_type="none",extend_param={})

```

释义获取vba模型运行结果，使用前要注意补充本地K线数据或分笔数据

参数

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| formula_name | str | 模型名称名 |
| stock_code | str | 模型主图代码形式如'stkcode.market'，如'000300.SH' |
| period | str | K线周期类型，可选范围：'tick':分笔线，'1d':日线，'1m':分钟线，'3m':三分钟线，'5m':5分钟线，'15m':15分钟线，'30m':30分钟线，'1h':小时线，'1w':周线，'1mon':月线，'1q':季线，'1hy':半年线，'1y':年线 |
| start_time | str | 模型运行起始时间，形如:'20200101'，默认为空视为最早 |
| end_time | str | 模型运行截止时间，形如:'20200101'，默认为空视为最新 |
| count | int | 模型运行范围为向前 count 根 bar，默认为 -1 运行所有 bar |
| dividend_type | str | 复权方式，默认为主图除权方式，可选范围：'none':不复权，'front':向前复权，'back':向后复权，'front_ratio':等比向前复权，'back_ratio':等比向后复权 |
| extend_param | dict | 模型的入参,{"模型名:参数名":参数值},例如在跑模型MA时，{'MA:n1':1};入参可以添加__basket:dict,组合模型的股票池权重,形如{'__basket':{'600000.SH':0.06,'000001.SZ':0.01}}，如果在跑一个模型1的时候，模型1调用了模型2，如果只想修改模型2的参数可以传{'模型2:参数':参数值} |

返回值返回：dict{ 'dbt':0,#返回数据类型，0:全部历史数据 'timelist':[...],#返回数据时间范围list, 'outputs':{'var1':[...],'var2':[...]}#输出变量名：变量值list }

示例

```python
def handlebar(ContextInfo):
    basket={'600000.SH':0.06,'000001.SZ':0.01}
    argsDict={'a':100,'__basket':basket}
    modelRet=call_formula('单股模型示范','000300.SH','1d','20240101','20240201',-1,"none",argsDict)
    print(modelRet)


```

###### #call_formula_batch - 批量调用模型

原型

```python
call_formula_batch(formula_names,stock_codes,period,start_time="",end_time="",count=-1,dividend_type="none",extend_params=[])


```

释义批量获取vba模型运行结果，使用前要注意补充本地K线数据或分笔数据

参数

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| formula_names | list | 包含要批量运行的模型名 |
| stock_codes | list | 包含要批量运行的模型主图代码形式'stkcode.market'，如'000300.SH' |
| period | str | K线周期类型，可选范围：'tick':分笔线，'1d':日线，'1m':分钟线，'3m':三分钟线，'5m':5分钟线，'15m':15分钟线，'30m':30分钟线，'1h':小时线，'1w':周线，'1mon':月线，'1q':季线，'1hy':半年线，'1y':年线 |
| start_time | str | 模型运行起始时间，形如:'20200101'，默认为空视为最早 |
| end_time | str | 模型运行截止时间，形如:'20200101'，默认为空视为最新 |
| count | int | 模型运行范围为向前 count 根 bar，默认为 -1 运行所有 bar |
| dividend_type | str | 复权方式，默认为主图除权方式，可选范围：'none':不复权，'front':向前复权，'back':向后复权，'front_ratio':等比向前复权，'back_ratio':等比向后复权 |
| extend_params | list | 包含每个模型的入参,[{"模型名:参数名":参数值}],例如在跑模型MA时，{'MA:n1':1};入参可以添加__basket:dict,组合模型的股票池权重,形如{'__basket':{'600000.SH':0.06,'000001.SZ':0.01}}，如果在跑一个模型1的时候，模型1调用了模型2，如果只想修改模型2的参数可以传{'模型2:参数':参数值} |

返回值

示例

```python

def handlebar(ContextInfo):
    formulas=['testModel1','testModel2']
    codes=['600000.SH','000001.SZ']
    basket={'600000.SH':0.06,'000001.SZ':0.01}
    args=[{'a':100,'__basket':basket},{'a':200,'__basket':basket}]
    modelRet=call_formula_batch(formulas,codes,'1d',extend_params=args);
    print(modelRet)


```

###### #ContextInfo.get_svol - 根据代码获取对应股票的内盘成交量

原型

```python
ContextInfo.get_svol(stockcode)

```

释义

根据代码获取对应股票的内盘成交量

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | 股票代码，如 '000001.SZ'，缺省值''，默认为当前图代码 |

返回值int:内盘成交量

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	data = C.get_svol('000001.SZ')
	print(data)

```

```python
339072

```

###### #ContextInfo.get_bvol - 根据代码获取对应股票的外盘成交量

原型

```python
ContextInfo.get_bvol(stockcode)

```

释义

根据代码获取对应股票的外盘成交量

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | 股票代码，如 '000001.SZ'，缺省值''，默认为当前图代码 |

返回值

int:外盘成交量

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	data = C.get_bvol('000001.SZ')
	print(data)

```

```python
301794

```

###### #ContextInfo.get_turnover_rate - 获取换手率

提示

使用之前需要下载财务数据(在财务数据下载中)以及日线数据

如果不补充股本数据,将使用最新流通股本计算历史换手率,可能会造成历史换手率不正确

原型

```python
ContextInfo.get_turnover_rate(stock_list,startTime,endTime)

```

释义

获取换手率

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stock_list | list | 股票列表，如['600000.SH','000001.SZ'] |
| startTime | string | 起始时间，如'20170101' |
| endTime | string | 结束时间，如'20180101' |

返回值

pandas.Dataframe

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	data = C.get_turnover_rate(['000002.SZ'],'20170101','20170301')
	print(data)

```

```python
          000002.SZ
20170103   0.002235
20170104   0.003415
20170105   0.003194
20170106   0.002430
20170109   0.001555
20170110   0.001639
20170111   0.001737
20170113   0.010962
20170116   0.005698
20170117   0.003307
20170118   0.003345
20170119   0.002234
20170120   0.002215
20170123   0.001611
20170124   0.001641
20170125   0.001593
20170126   0.001455
20170203   0.001122
20170206   0.001453
20170207   0.001793
20170208   0.001855
20170209   0.006996
20170210   0.003450
20170213   0.002937
20170214   0.003808
20170215   0.002959
20170216   0.001762
20170217   0.002041
20170220   0.002549
20170221   0.005529
20170222   0.002321
20170223   0.001974
20170224   0.002241
20170227   0.003022
20170228   0.001645
20170301   0.002581


```

###### #ContextInfo.get_longhubang - 获取龙虎榜数据

原型

```python
ContextInfo.get_longhubang(stock_list, startTime, endTime)

```

释义

获取龙虎榜数据

参数

| 参数名称 | 类型 | 描述 |
| --- | --- | --- |
| stock_list | list | 股票列表，如 ['600000.SH', '600036.SH'] |
| startTime | str | 起始时间，如 '20170101' |
| endTime | str | 结束时间，如 '20180101' |

返回值

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| stockCode | str | 股票代码 |
| stockName | str | 股票名称 |
| date | datetime | 上榜日期 |
| reason | str | 上榜原因 |
| close | float | 收盘价 |
| SpreadRate | float | 涨跌幅 |
| TurnoverVolume | float | 成交量 |
| Turnover_Amount | float | 成交金额 |
| buyTraderBooth | pandas.DataFrame | 买方席位 |
| sellTraderBooth | pandas.DataFrame | 卖方席位 |

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| traderName | str | 交易营业部名称 |
| buyAmount | float | 买入金额 |
| buyPercent | float | 买入金额占总成交占比 |
| sellAmount | float | 卖出金额 |
| sellPercent | float | 卖出金额占总成交占比 |
| totalAmount | float | 该席位总成交金额 |
| rank | int | 席位排行 |
| direction | int | 买卖方向 |

示例

```python
#### coding:gbk

def init(C):
    return

def handlebar(C):
    print(C.get_longhubang(['000002.SZ'],'20100101','20180101'))

```

```python
 stockCode stockName                 date                  reason  \
0   000002.SZ       万科Ａ  2010-12-21 00:00:00        日价格涨幅偏离值达7%以上的证券   
1   000002.SZ       万科Ａ  2013-01-21 00:00:00        日价格涨幅偏离值达7%以上的证券   
2   000002.SZ       万科Ａ  2013-06-28 00:00:00        日价格涨幅偏离值达7%以上的证券   
3   000002.SZ       万科Ａ  2014-12-31 00:00:00        日价格涨幅偏离值达7%以上的证券   
4   000002.SZ       万科Ａ  2015-12-01 00:00:00        日价格涨幅偏离值达7%以上的证券   
5   000002.SZ       万科Ａ  2015-12-02 00:00:00  连续三个交易日内涨幅偏离值累计达20%的证券   
6   000002.SZ       万科Ａ  2015-12-02 00:00:00        日价格涨幅偏离值达7%以上的证券   
7   000002.SZ       万科Ａ  2015-12-09 00:00:00        日价格涨幅偏离值达7%以上的证券   
8   000002.SZ       万科Ａ  2015-12-17 00:00:00        日价格涨幅偏离值达7%以上的证券   
9   000002.SZ       万科Ａ  2015-12-18 00:00:00        日价格涨幅偏离值达7%以上的证券   
10  000002.SZ       万科Ａ  2016-07-04 00:00:00        日价格跌幅偏离值达7%以上的证券   
11  000002.SZ       万科Ａ  2016-07-05 00:00:00        日价格跌幅偏离值达7%以上的证券   
12  000002.SZ       万科Ａ  2016-07-05 00:00:00  连续三个交易日内跌幅偏离值累计达20%的证券   
13  000002.SZ       万科Ａ  2016-08-04 00:00:00        日价格涨幅偏离值达7%以上的证券   
14  000002.SZ       万科Ａ  2016-08-12 00:00:00        日价格涨幅偏离值达7%以上的证券   
15  000002.SZ       万科Ａ  2016-08-15 00:00:00        日价格涨幅偏离值达7%以上的证券   
16  000002.SZ       万科Ａ  2016-08-16 00:00:00  连续三个交易日内涨幅偏离值累计达20%的证券   
17  000002.SZ       万科Ａ  2016-08-16 00:00:00        日价格涨幅偏离值达7%以上的证券   
18  000002.SZ       万科Ａ  2016-08-31 00:00:00        日价格涨幅偏离值达7%以上的证券   
19  000002.SZ       万科Ａ  2016-11-09 00:00:00        日价格涨幅偏离值达7%以上的证券   
20  000002.SZ       万科Ａ  2017-01-13 00:00:00        日价格涨幅偏离值达7%以上的证券   
21  000002.SZ       万科Ａ  2017-06-23 00:00:00        日价格涨幅偏离值达7%以上的证券   
22  000002.SZ       万科Ａ  2017-06-26 00:00:00  连续三个交易日内涨幅偏离值累计达20%的证券   
23  000002.SZ       万科Ａ  2017-06-26 00:00:00        日价格涨幅偏离值达7%以上的证券   
24  000002.SZ       万科Ａ  2017-09-07 00:00:00        日价格涨幅偏离值达7%以上的证券   
25  000002.SZ       万科Ａ  2017-11-21 00:00:00        日价格涨幅偏离值达7%以上的证券   
26  000002.SZ       万科Ａ  2021-02-25 00:00:00           日涨幅偏离值达到7%的证券   
27  000002.SZ       万科Ａ  2022-11-11 00:00:00           日涨幅偏离值达到7%的证券   
28  000002.SZ       万科Ａ  2022-11-29 00:00:00           日涨幅偏离值达到7%的证券   

                 close           SpreadRate      TurnoverVolume  \
0   9.1300000000000008                   10  29708.793799999999   
1   11.130000000000001   9.9800000000000004  2343.0893000000001   
2   9.8499999999999996   8.3599999999999994  23490.928500000002   
3                 13.9   9.9700000000000006  48995.445899999999   
4   16.579999999999998                10.02  37501.637000000002   
5   18.239999999999998                10.01  121600.59819999999   
6   18.239999999999998                10.01  121600.59819999999   
7   19.550000000000001                10.02          35985.1973   
8   22.210000000000001                   10  25833.926500000001   
9                24.43                   10  22389.840199999999   
10  21.989999999999998  -9.9900000000000002              426.63   
11  19.789999999999999                  -10  19905.759999999998   
12  19.789999999999999                  -10  19905.759999999998   
13  19.670000000000002                10.01  37134.658199999998   
14  22.780000000000001                   10  37487.086199999998   
15  25.059999999999999                10.01  32311.062999999998   
16               27.57                10.02  33347.805800000002   
17               27.57                10.02  33347.805800000002   
18               24.93                10.02  23831.257399999999   
19  26.300000000000001   8.5899999999999999  40171.613899999997   
20  21.809999999999999   6.9100000000000001          10642.6641   
21               24.07                10.01  12511.867700000001   
22               26.48                10.01          17111.8298   
23               26.48                10.01          17111.8298   
24  25.969999999999999   9.1199999999999992          12745.6991   
25  31.789999999999999                   10  10817.886200000001   
26  32.990000000000002                   10  25954.038499999999   
27               15.76   9.9800000000000004  29116.540400000002   
28  18.829999999999998   9.9900000000000002  25456.029699999999   
...

```

###### #ContextInfo.get_north_finance_change - 获取对应周期的北向数据

原型

```python
ContextInfo.get_north_finance_change(period)

```

释义

获取对应周期的北向数据

参数

| 字段名 | 数据类型 | 描述 |
| --- | --- | --- |
| period | str | 数据周期 |

返回值

| 字段名 | 数据类型 | 描述 |
| --- | --- | --- |
| hgtNorthBuyMoney | int | HGT北向买入资金 |
| hgtNorthSellMoney | int | HGT北向卖出资金 |
| hgtSouthBuyMoney | int | HGT南向买入资金 |
| hgtSouthSellMoney | int | HGT南向卖出资金 |
| sgtNorthBuyMoney | int | SGT北向买入资金 |
| sgtNorthSellMoney | int | SGT北向卖出资金 |
| sgtSouthBuyMoney | int | SGT南向买入资金 |
| sgtSouthSellMoney | int | SGT南向卖出资金 |
| hgtNorthNetInFlow | int | HGT北向资金净流入 |
| hgtNorthBalanceByDay | int | HGT北向当日资金余额 |
| hgtSouthNetInFlow | int | HGT南向资金净流入 |
| hgtSouthBalanceByDay | int | HGT南向当日资金余额 |
| sgtNorthNetInFlow | int | SGT北向资金净流入 |
| sgtNorthBalanceByDay | int | SGT北向当日资金余额 |
| sgtSouthNetInFlow | int | SGT南向资金净流入 |
| sgtSouthBalanceByDay | int | SGT南向当日资金余额 |

示例：

```python
#### coding = gbk
def init(C):
    return
#### 获取市场北向数据
def handlebar(C):
    print(C.get_north_finance_change('1d'))

```

```python
{1416153600000: {"hgtNorthBuyMoney": 120820000, "hgtNorthSellMoney": 0,
"hgtSouthBuyMoney": 1772000000, "hgtSouthSellMoney": 84000000,
"sgtNorthBuyMoney": 0, "sgtNorthSellMoney": 0, "sgtSouthBuyMoney": 0,
"sgtSouthSellMoney": 0, "hgtNorthNetInFlow": 13000000000, "hgtNorthBalanceByDay": 0,
"hgtSouthNetInFlow": 1768000000, "hgtSouthBalanceByDay": 8732000000,
"sgtNorthNetInFlow": 0, "sgtNorthBalanceByDay": 0, "sgtSouthNetInFlow": 0, "sgtSouthBalanceByDay": 0}}

```

###### #ContextInfo.get_hkt_details - 获取指定品种的持股明细

原型

```python
ContextInfo.get_hkt_details(stockcode)

```

释义

获取指定品种的持股明细

参数

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| stockcode | string | 必须是'stock.market'形式 |

返回值

| 参数名称 | 数据类型/单位 | 描述 |
| --- | --- | --- |
| stockCode | str | 股票代码 |
| ownSharesCompany | str | 机构名称 |
| ownSharesAmount | int | 持股数量 |
| ownSharesMarketValue | float | 持股市值 |
| ownSharesRatio | float | 持股数量占比 |
| ownSharesNetBuy | float | 净买入金额（当日持股-前一日持股） |

示例：

```python
#### coding = gbk
def init(C):
    return
def handlebar(C):
    data = C.get_hkt_details('600000.SH')
    print(data)

```

```python
{1696694400053: {"stockCode": "600000.SH", "ownSharesCompany": "香港中央结算有限公司",
"ownSharesAmount": 15, "ownSharesMarketValue": 106.50000000000001,
"ownSharesRatio": 0.0, "ownSharesNetBuy": 0.0}}

```

###### #ContextInfo.get_hkt_statistics - 获取指定品种的持股统计

原型

```python
ContextInfo.get_hkt_statistics(stockcode)

```

释义

获取指定品种的持股统计

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | 必须是'stock.market'形式 |

返回值

根据stockcode返回一个dict，该字典的key值是北向持股统计数据的时间戳，其值仍然是一个dict，其值的key值是北向持股统计数据的字段类型，其值是对应字段的值，该字典数据key值有：

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockCode | string | 股票代码 |
| ownSharesAmount | float | 持股数量，单位：股 |
| ownSharesMarketValue | float | 持股市值，单位：元 |
| ownSharesRatio | float | 持股数量占比，单位：% |
| ownSharesNetBuy | float | 净买入，单位：元，浮点数（当日持股-前一日持股） |

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):

	print(C.get_hkt_statistics('600000.SH'))

```

```python
{1699200000000: {'stockCode': '600000.SH', 'ownSharesAmount': 607853523, 'ownSharesMarketValue': 4218503449.6200004, 'ownSharesRatio': 2.07, 'ownSharesNetBuy': -5461620.530932084}}

```

###### #get_etf_info - 根据ETF基金代码获取ETF申赎清单及对应成分股数据

原型

```python
get_etf_info(stockcode)

```

释义

根据ETF基金代码获取ETF申赎清单及对应成分股数据,每日盘前更新

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | ETF基金代码如"510050.SH" |

返回值

一个多层嵌套的dict

示例

```python
#### coding:gbk
def init(C):
    pass
    
def handlebar(C):
    d = get_etf_info("510050.SH")
    print(d)

```

```python
{'etfCode': '510050', 'etfExchID': 'SH', 'prCode': '510050', 'cashBalance': 17838.95, 'maxCashRatio': 0.5, 'reportUnit': 900000, 'navPerCU': 2234087.74, 'nav': 2.4823, 'ecc': 13245.23, 'needPublish': 1, 'enableCreation': 1, 'enableRedemption': 1, 'creationLimit': 0, 'redemptionLimit': 0, 'type': 0, 'tradingDay': '', 'preTradingDay': '', 'stocks': {'600028.SH': {'componentExchID': 'SH', 'componentCode': '600028', 'componentVolume': 6300, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600030.SH': {'componentExchID': 'SH', 'componentCode': '600030', 'componentVolume': 3200, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600031.SH': {'componentExchID': 'SH', 'componentCode': '600031', 'componentVolume': 2000, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600036.SH': {'componentExchID': 'SH', 'componentCode': '600036', 'componentVolume': 4100, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600048.SH': {'componentExchID': 'SH', 'componentCode': '600048', 'componentVolume': 2400, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600050.SH': {'componentExchID': 'SH', 'componentCode': '600050', 'componentVolume': 6300, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600089.SH': {'componentExchID': 'SH', 'componentCode': '600089', 'componentVolume': 1700, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600104.SH': {'componentExchID': 'SH', 'componentCode': '600104', 'componentVolume': 1500, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600111.SH': {'componentExchID': 'SH', 'componentCode': '600111', 'componentVolume': 800, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600150.SH': {'componentExchID': 'SH', 'componentCode': '600150', 'componentVolume': 700, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600276.SH': {'componentExchID': 'SH', 'componentCode': '600276', 'componentVolume': 1500, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600309.SH': {'componentExchID': 'SH', 'componentCode': '600309', 'componentVolume': 600, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600406.SH': {'componentExchID': 'SH', 'componentCode': '600406', 'componentVolume': 1300, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600436.SH': {'componentExchID': 'SH', 'componentCode': '600436', 'componentVolume': 100, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600438.SH': {'componentExchID': 'SH', 'componentCode': '600438', 'componentVolume': 900, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600519.SH': {'componentExchID': 'SH', 'componentCode': '600519', 'componentVolume': 200, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600690.SH': {'componentExchID': 'SH', 'componentCode': '600690', 'componentVolume': 1300, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600809.SH': {'componentExchID': 'SH', 'componentCode': '600809', 'componentVolume': 200, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600887.SH': {'componentExchID': 'SH', 'componentCode': '600887', 'componentVolume': 2100, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600893.SH': {'componentExchID': 'SH', 'componentCode': '600893', 'componentVolume': 400, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600900.SH': {'componentExchID': 'SH', 'componentCode': '600900', 'componentVolume': 3200, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '600905.SH': {'componentExchID': 'SH', 'componentCode': '600905', 'componentVolume': 4800, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601012.SH': {'componentExchID': 'SH', 'componentCode': '601012', 'componentVolume': 2000, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601088.SH': {'componentExchID': 'SH', 'componentCode': '601088', 'componentVolume': 1100, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601166.SH': {'componentExchID': 'SH', 'componentCode': '601166', 'componentVolume': 4800, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601225.SH': {'componentExchID': 'SH', 'componentCode': '601225', 'componentVolume': 1300, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601288.SH': {'componentExchID': 'SH', 'componentCode': '601288', 'componentVolume': 10600, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601318.SH': {'componentExchID': 'SH', 'componentCode': '601318', 'componentVolume': 3600, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601390.SH': {'componentExchID': 'SH', 'componentCode': '601390', 'componentVolume': 3400, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601398.SH': {'componentExchID': 'SH', 'componentCode': '601398', 'componentVolume': 11600, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601601.SH': {'componentExchID': 'SH', 'componentCode': '601601', 'componentVolume': 1100, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601628.SH': {'componentExchID': 'SH', 'componentCode': '601628', 'componentVolume': 600, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601633.SH': {'componentExchID': 'SH', 'componentCode': '601633', 'componentVolume': 400, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601668.SH': {'componentExchID': 'SH', 'componentCode': '601668', 'componentVolume': 6900, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601669.SH': {'componentExchID': 'SH', 'componentCode': '601669', 'componentVolume': 2900, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601728.SH': {'componentExchID': 'SH', 'componentCode': '601728', 'componentVolume': 5200, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601857.SH': {'componentExchID': 'SH', 'componentCode': '601857', 'componentVolume': 3800, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601888.SH': {'componentExchID': 'SH', 'componentCode': '601888', 'componentVolume': 300, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601899.SH': {'componentExchID': 'SH', 'componentCode': '601899', 'componentVolume': 5500, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601919.SH': {'componentExchID': 'SH', 'componentCode': '601919', 'componentVolume': 2100, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '601988.SH': {'componentExchID': 'SH', 'componentCode': '601988', 'componentVolume': 6900, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '603259.SH': {'componentExchID': 'SH', 'componentCode': '603259', 'componentVolume': 700, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '603288.SH': {'componentExchID': 'SH', 'componentCode': '603288', 'componentVolume': 600, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '603501.SH': {'componentExchID': 'SH', 'componentCode': '603501', 'componentVolume': 200, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '603799.SH': {'componentExchID': 'SH', 'componentCode': '603799', 'componentVolume': 500, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '603986.SH': {'componentExchID': 'SH', 'componentCode': '603986', 'componentVolume': 200, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '688041.SH': {'componentExchID': 'SH', 'componentCode': '688041', 'componentVolume': 308, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '688111.SH': {'componentExchID': 'SH', 'componentCode': '688111', 'componentVolume': 77, 'ReplaceFlag': 50, 'ReplaceRatio': 0.0, 'ReplaceBalance': 23582.79}, '688599.SH': {'componentExchID': 'SH', 'componentCode': '688599', 'componentVolume': 363, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}, '688981.SH': {'componentExchID': 'SH', 'componentCode': '688981', 'componentVolume': 656, 'ReplaceFlag': 49, 'ReplaceRatio': 0.1, 'ReplaceBalance': 0.0}}}


```

###### #get_etf_iopv - 根据ETF基金代码获取ETF的基金份额参考净值

原型

```python
get_etf_iopv(stockcode)

```

释义

根据ETF基金代码获取ETF的基金份额参考净值

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | ETF基金代码如"510050.SH" |

返回值

float类型值,IOPV，基金份额参考净值

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	print(get_etf_iopv("510050.SH"))

```

```python
2.3079

```

###### #ContextInfo.get_local_data - 获取本地行情数据【不推荐】

注意

本函数用于仅用于获取本地历史行情数据，使用前请确保已通过download_history_data在新窗口打开下载过历史行情数据

原型

```python
ContextInfo.get_local_data(
    stock_code,
    start_time='',
    end_time='',
    period='1d',
    divid_type='none',
    count=-1)

```

释义

获取本地行情数据

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stock_code | string | 默认参数，合约代码格式为code.market，不指定时为当前图合约 |
| start_time | string | 默认参数，开始时间，格式为 '20171209' 或 '20171209010101' |
| end_time | string | 默认参数，结束时间，格式同start_time |
| period | string | 默认参数，K线类型，可选值包括：'tick'：分笔线（只用于获取'quoter'字段数据）、'realtime': 实时线、'1d'：日线'md'：多日线、'1m'：1分钟线、'3m'：3分钟线'5m'：5分钟线、'15m'：15分钟线、'30m'：30分钟线'mm'：多分钟线、'1h'：小时线、'mh'：多小时线'1w'：周线、'1mon'：月线、'1q'：季线'1hy'：半年线、'1y'：年线 |
| dividend_type | string | 除复权种类，可选值：'none'：不复权'front'：向前复权'back'：向后复权'front_ratio'：等比向前复权'back_ratio'：等比向后复权 |
| count | int | 当count大于等于0时：如果指定了start_time和end_time，则以end_time为基准向前取count条数据；如果start_time和end_time缺省，则默认取本地数据最新的count条数据；如果start_time、end_time和count都缺省时，则默认取本地全部数据。 |

返回值

返回一个dict，键值为timetag，value为另一个dict(valuedict)

| 字段 | 数据类型 | 含义 |
| --- | --- | --- |
| lastPrice | float | 最新价 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| lastClose | float | 前收盘价 |
| amount | float | 成交额 |
| volume | float | 成交量 |
| pvolume | float | 原始成交量 |
| stockStatus | int | 作废 参考openInt |
| openInt | float | 若是股票，则openInt含义为股票状态，非股票则是持仓量openInt字段说明在新窗口打开 |
| lastSettlementPrice | float | 昨结算价 |
| askPrice | list | 委卖价 |
| bidPrice | list | 委买价 |
| askVol | list | 委卖量 |
| bidVol | list | 委买量 |
| settlementPrice | float | 今结算价 |

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| amount | float | 成交额 |
| volume | float | 成交量 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| close | float | 收盘价 |

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	data = C.get_local_data(stock_code='600000.SH',start_time='20220101',end_time='20220131',period='1d',divid_type='none')
	print(data)

```

```python
{1641225600000: {'open': 8.54, 'high': 8.58, 'low': 8.52, 'close': 8.57, 'volume': 377076, 'amount': 322145532.0}, 1641312000000: {'open': 8.57, 'high': 8.68, 'low': 8.56, 'close': 8.64, 'volume': 554591, 'amount': 478834470.0}, 1641398400000: {'open': 8.66, 'high': 8.66, 'low': 8.56, 'close': 8.57, 'volume': 410311, 'amount': 352720656.0}, 1641484800000: {'open': 8.57, 'high': 8.73, 'low': 8.57, 'close': 8.71, 'volume': 630183, 'amount': 546456194.0}, 1641744000000: {'open': 8.72, 'high': 8.78, 'low': 8.66, 'close': 8.72, 'volume': 340553, 'amount': 296601230.0}, 1641830400000: {'open': 8.74, 'high': 8.78, 'low': 8.69, 'close': 8.73, 'volume': 426461, 'amount': 373093384.0}, 1641916800000: {'open': 8.75, 'high': 8.75, 'low': 8.63, 'close': 8.69, 'volume': 412407, 'amount': 358535694.0}, 1642003200000: {'open': 8.73, 'high': 8.85, 'low': 8.69, 'close': 8.72, 'volume': 489237, 'amount': 429003208.0}, 1642089600000: {'open': 8.72, 'high': 8.72, 'low': 8.57, 'close': 8.59, 'volume': 510607, 'amount': 440215953.0}, 1642348800000: {'open': 8.57, 'high': 8.63, 'low': 8.57, 'close': 8.57, 'volume': 221780, 'amount': 190459847.0}, 1642435200000: {'open': 8.58, 'high': 8.66, 'low': 8.55, 'close': 8.63, 'volume': 399952, 'amount': 344181260.0}, 1642521600000: {'open': 8.63, 'high': 8.66, 'low': 8.61, 'close': 8.64, 'volume': 262577, 'amount': 226931297.0}, 1642608000000: {'open': 8.66, 'high': 8.82, 'low': 8.64, 'close': 8.8, 'volume': 828420, 'amount': 724160483.0}, 1642694400000: {'open': 8.78, 'high': 8.8, 'low': 8.72, 'close': 8.76, 'volume': 475725, 'amount': 416684184.0}, 1642953600000: {'open': 8.79, 'high': 8.79, 'low': 8.66, 'close': 8.69, 'volume': 324897, 'amount': 282465419.0}, 1643040000000: {'open': 8.68, 'high': 8.68, 'low': 8.56, 'close': 8.56, 'volume': 433124, 'amount': 372488759.0}, 1643126400000: {'open': 8.57, 'high': 8.59, 'low': 8.54, 'close': 8.57, 'volume': 234820, 'amount': 201130974.0}, 1643212800000: {'open': 8.55, 'high': 8.56, 'low': 8.45, 'close': 8.45, 'volume': 562810, 'amount': 477716811.0}, 1643299200000: {'open': 8.48, 'high': 8.51, 'low': 8.41, 'close': 8.41, 'volume': 439938, 'amount': 372256637.0}}


```

###### #ContextInfo.get_history_data - 获取历史行情数据【不推荐】

警告

原型

```python
ContextInfo.get_history_data(
    len, 
    period, 
    field, 
    dividend_type = 0,
    skip_paused = True)

```

释义

获取历史行情数据

参数

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| len | int | 需获取的历史数据长度 |
| period | string | 需获取的历史数据周期，可选值包括：'tick'：分笔线、'1d'：日线、'1m'：1分钟线'3m'：3分钟线、'5m'：5分钟线、'15m'：15分钟线'30m'：30分钟线、'1h'：小时线、'1w'：周线'1mon'：月线、'1q'：季线、'1hy'：半年线'1y'：年线 |
| field | string | 需获取的历史数据的类型，可选值包括：'open'：开盘价'high'：最高价'low'：最低价'close'：收盘价'quoter'：详细报价（结构见get_market_data方法） |
| dividend_type | int | 默认参数，除复权，默认不复权，可选值包括：0：不复权1：向前复权2：向后复权3：等比向前复权4：等比向后复权 |
| skip_paused | bool | 默认参数，是否停牌填充，默认填充 |

返回值一个字典dict结构，key 为 stockcode.market, value 为行情数据 list，list 中第 0 位为最早的价格，第 1 位为次早价格，依次下去。

示例

```python
#### coding = gbk
def init(C):
	C.stock_list = ["000001.SZ","600519.SH", "510050.SH"]
	C.set_universe(C.stock_list)

def handlebar(C):
	data = C.get_history_data(2, '1d', 'close')
	print(data)


```

```python
{'000001.SZ': [10.41, 10.41], '510050.SH': [2.492, 2.492], '600519.SH': [1683.02, 1683.02]}
{'000001.SZ': [10.41, 10.41], '510050.SH': [2.492, 2.492], '600519.SH': [1683.02, 1790.6000000000001]}
{'000001.SZ': [10.41, 10.61], '510050.SH': [2.492, 2.521], '600519.SH': [1683.02, 1790.94]}
{'000001.SZ': [10.41, 10.620000000000001], '510050.SH': [2.492, 2.52], '600519.SH': [1683.02, 1790.94]}
{'000001.SZ': [10.41, 10.620000000000001], '510050.SH': [2.492, 2.521], '600519.SH': [1683.02, 1790.99]}
{'000001.SZ': [10.41, 10.620000000000001], '510050.SH': [2.492, 2.521], '600519.SH': [1683.02, 1791.1000000000001]}
{'000001.SZ': [10.41, 10.620000000000001], '510050.SH': [2.492, 2.521], '600519.SH': [1683.02, 1791.1000000000001]}
{'000001.SZ': [10.41, 10.620000000000001], '510050.SH': [2.492, 2.521], '600519.SH': [1683.02, 1791.0]}

```

###### #ContextInfo.get_market_data() - 获取行情数据【不推荐】

提示

推荐使用ContextInfo.get_market_data_ex()在新窗口打开

原型

```python
ContextInfo.get_market_data(
    fields, 
    stock_code = [], 
    start_time = '', 
    end_time = '',
    skip_paused = True, 
    period = 'follow', 
    dividend_type = 'follow', 
    count = -1)

```

释义

获取行情数据

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| fields | 字段列表 | 可选值包括：'open': 开'high': 高'low': 低'close': 收'volume': 成交量'amount': 成交额'settle': 结算价'quoter': 分笔数据（包括历史） |
| stock_code | 默认参数，合约代码列表 | 合约格式为code.market，例如 '600000.SH'，不指定时为当前图合约 |
| start_time | 默认参数，时间戳 | 开始时间，格式为 '20171209' 或 '20171209010101' |
| end_time | 默认参数，时间戳 | 结束时间，格式为 '20171209' 或 '20171209010101' |
| skip_paused | 默认参数，布尔值 | 如何处理停牌数据：true：如果是停牌股，会自动填充未停牌前的价格作为停牌日的价格false：停牌数据为 NaN |
| period | string | 需获取的历史数据周期，可选值包括：'tick'：分笔线、'1d'：日线、'1m'：1分钟线'3m'：3分钟线、'5m'：5分钟线、'15m'：15分钟线'30m'：30分钟线、'1h'：小时线、'1w'：周线'1mon'：月线、'1q'：季线、'1hy'：半年线'1y'：年线 |
| dividend_type | 默认参数，字符串 | 缺省值为 'none'，除复权，可选值包括：'none'：不复权'front'：向前复权'back'：向后复权'front_ratio'：等比向前复权'back_ratio'：等比向后复权 |
| count | 默认参数，整数 | 缺省值为 -1。当大于等于 0 时，效果与get_history_data保持一致 |

| count 取值 | 时间设置是否生效 | 开始时间和结束时间设置效果 |
| --- | --- | --- |
| count >= 0 | 生效 | 返回数量取决于开始时间与结束时间和count与结束时间的交集 |
| count = -1 | 生效 | 同时设置开始时间和结束时间，在所设置的时间段内取值 |
| count = -1 | 生效 | 开始时间结束时间都不设置，取当前最新bar的值 |
| count = -1 | 生效 | 只设置开始时间，取所设开始时间到当前时间的值 |
| count = -1 | 生效 | 只设置结束时间，取股票上市第一根 bar 到所设结束时间的值 |

返回值

| count | 字段数量 | 股票数量 | 时间点 | 返回类型 |
| --- | --- | --- | --- | --- |
| =-1 | =1 | =1 | =1 | float |
| =-1 | >1 | =1 | 默认值 | pandas.Series |
| >=-1 | >=1 | =1 | >=1 | pandas.DataFrame(字段数量和时间点不同时为1) |
| =-1 | >=1 | >1 | 默认值 | pandas.DataFrame |
| >1 | =1 | =1 | =1 | pandas.DataFrame |
| >=-1 | >=1 | >1 | >=1 | pandas.Panel |

示例

```python
#### coding = gbk
def init(C):
    C.stock_list = ["000001.SZ","600519.SH", "510050.SH"]
	
def handlebar(C):
    data1 = C.get_market_data(["close"],["000001.SZ"],start_time = "20231106",end_time = "20231106", count = -1) # 返回float值
    data2 = C.get_market_data(["close","open"],["000001.SZ"], count = -1) # 返回pandas.Series
    data3 = C.get_market_data(["close","open"],C.stock_list, count = -1) # 返回pandas.DataFrame
    data4 = C.get_market_data(["open","high", "low", "close"],C.stock_list,count = 20) # 返回pandas.Panel

    print(data1)
    print(data2)
    print(data3)
    print(data4)



```

```python
10.69

```

```python
close    10.60
open     10.66
dtype: float64


```

```python
              close      open
000001.SZ    10.590    10.660
600519.SH  1794.000  1805.000
510050.SH     2.522     2.528

```

```python
Dimensions: 3 (items) x 20 (major_axis) x 4 (minor_axis)
Items axis: 000001.SZ to 600519.SH
Major_axis axis: 20231011 to 20231107
Minor_axis axis: open to close
<class 'pandas.core.panel.Panel'>

```

##### #获取财务数据

获取财务数据前，请先通过界面端数据管理 - 财务数据下载

提示

财务数据接口通过读取下载本地的数据取数，使用前需要补充本地数据。除公告日期和报表截止日期为时间戳毫秒格式其他单位为元或 %，数据主要包括资产负债表(ASHAREBALANCESHEET)、利润表（ASHAREINCOME）、现金流量表（ASHARECASHFLOW）、股本表（CAPITALSTRUCTURE）的主要字段数据以及经过计算的主要财务指标数据（PERSHAREINDEX）。建议使用本文档对照表中的英文表名和迅投英文字段，表名不区分大小写。

###### #ContextInfo.get_financial_data - 获取财务数据

财务数据接口有两种用法，入参和返回值不同，具体如下

#### #用法1

原型

```python
ContextInfo.get_financial_data(fieldList, stockList, startDate, enDate, report_type = 'announce_time')

```

释义

获取财务数据，方法1

参数

| 字段名 | 类型 | 释义与用例 |
| --- | --- | --- |
| fieldList | List（必须） | 财报字段列表：['ASHAREBALANCESHEET.fix_assets', '利润表.净利润'] |
| stockList | List（必须） | 股票列表：['600000.SH', '000001.SZ'] |
| startDate | Str（必须） | 开始时间：'20171209' |
| endDate | Str（必须） | 结束时间：'20171212' |
| report_type | Str（可选） | 报表时间类型，可缺省，默认是按照数据的公告期为区分取数据，设置为 'report_time' 为按照报告期取数据，' announce_time' 为按照公告日期取数据 |

提示

选择按照公告期取数和按照报告期取数的区别：

报告日期是指财务报告所覆盖的会计时间段，而公告日期是指公司向外界公布该报告的具体时间点

若指定report_type为report_time，则不会考虑财报的公告日期，可能会取到未来数据

若指定report_type为announce_time，则会按财报实际发布日期返回数据，不会取到未来数据

例：

返回值

函数根据stockList代码列表,startDate,endDate时间范围，返回不同的的数据类型。如下：

| 代码数量 | 时间范围 | 返回类型 |
| --- | --- | --- |
| =1 | =1 | pandas.Series (index = 字段) |
| =1 | >1 | pandas.DataFrame (index = 时间, columns = 字段) |
| >1 | =1 | pandas.DataFrame (index = 代码, columns = 字段) |
| >1 | >1 | pandas.Panel (items = 代码, major_axis = 时间, minor_axis = 字段) |

示例

```python
#### coding:gbk
def init(C):
  pass

def handlebar(C):

  #取总股本和净利润
  fieldList = ['CAPITALSTRUCTURE.total_capital', '利润表.净利润']   
  stockList = ["000001.SZ","000002.SZ","430017.BJ"]
  startDate = '20171209'
  endDate = '20231204'
  data = C.get_financial_data(fieldList, stockList, startDate, endDate, report_type = 'report_time')
  print(data)

```

```python
<class 'pandas.core.panel.Panel'>
Dimensions: 3 (items) x 1453 (major_axis) x 2 (minor_axis)
Items axis: 000001.SZ to 430017.BJ
Major_axis axis: 20171211 to 20231204
Minor_axis axis: total_capital to 净利润

```

#### #用法2

原型

```python
ContextInfo.get_financial_data(tabname, colname, market, code, report_type = 'report_time', barpos)

```

与用法 1 可同时使用

释义

获取财务数据，方法2

参数

| 字段名 | 类型 | 释义与用例 |
| --- | --- | --- |
| tabname | Str（必须） | 表名：'ASHAREBALANCESHEET' |
| colname | Str（必须） | 字段名：'fix_assets' |
| market | Str（必须） | 市场：'SH' |
| code | Str（必须） | 代码：'600000' |
| report_type | Str（可选） | 报表时间类型，可缺省，默认是按照数据的公告期为区分取数据，设置为 'report_time' 为按照报告期取数据，' announce_time ' 为按照公告日期取数据 |
| barpos | number | 当前 bar 的索引 |

返回值

float：所取字段的数值

示例

```python
#### coding:gbk
def init(C):
  pass
	
def handlebar(C):
  index = C.barpos
  data = C.get_financial_data('ASHAREBALANCESHEET', 'fix_assets', 'SH', '600000', index)
  print(data)

```

```python
42758000000.0

```

###### #ContextInfo.get_raw_financial_data - 获取原始财务数据

提示

取原始财务数据,与get_financial_data相比不填充每个交易日的数据

原型

```python
ContextInfo.get_raw_financial_data(fieldList,stockList,startDate,endDate,report_type='announce_time')


```

释义

取原始财务数据,与get_financial_data相比不填充每个交易日的数据

参数

| 字段名 | 类型 | 释义与用例 |
| --- | --- | --- |
| fieldList | List（必须） | 字段列表：例如 ['资产负债表.固定资产','利润表.净利润'] |
| stockList | List（必须） | 股票列表：例如['600000.SH','000001.SZ'] |
| startDate | Str（必须） | 开始时间：例如 '20171209' |
| endDate | Str（必须） | 结束时间：例如 '20171212' |
| report_type | Str（可选） | 时间类型，可缺省，默认是按照数据的公告期为区分取数据，设置为 'report_time' 为按照报告期取数据，可选值:'announce_time','report_time' |

返回值

函数根据stockList代码列表,startDate,endDate时间范围，返回不同的的数据类型。如下：

| 代码数量 | 时间范围 | 返回类型 |
| --- | --- | --- |
| =1 | =1 | pandas.Series (index = 字段) |
| =1 | >1 | pandas.DataFrame (index = 时间, columns = 字段) |
| >1 | =1 | pandas.DataFrame (index = 代码, columns = 字段) |
| >1 | >1 | pandas.Panel (items = 代码, major_axis = 时间, minor_axis = 字段) |

示例

```python
#encoding:gbk
'''
获取财务数据
'''
import pandas as pd
import numpy as np
import talib

def to_zw(a):
	'''0.中文价格字符串'''
	import numpy as np
	try:
		header = '' if a > 0 else '-'
		if np.isnan(a):
			return '问题数据'
		if abs(a) < 1000:
			return header + str(int(a)) + "元"
		if abs(a) < 10000:
			return header + str(int(a))[0] + "千"
		if abs(a) < 100000000:
			return header + str(int(a))[:-4] + "万" + str(int(a))[-4] + '千'
		else:
			return header + str(int(a))[:-8] + "亿" + str(int(a))[-8:-4] + '万'
	except:
		print(f"问题数据{a}")
		return '问题数据'


def after_init(C):
	fieldList = ['ASHAREINCOME.net_profit_excl_min_int_inc','ASHAREINCOME.revenue'] # 字段表
	stockList = ['000001.SZ'] # 标的
	a=C.get_raw_financial_data(fieldList,stockList,'20150101','20300101',report_type = 'report_time') # 获取原始财务数据
	# print(a)
	for stock in a:
		for key in a[stock]:
			for t in a[stock][key]:
				print(key, timetag_to_datetime(int(t),'%Y%m%d'), to_zw(a[stock][key][t]))
			print('-' *22)
		print('-' *22)


```

```python

ASHAREINCOME.net_profit_excl_min_int_inc 20150331 56亿2900万
ASHAREINCOME.net_profit_excl_min_int_inc 20150630 115亿8500万
ASHAREINCOME.net_profit_excl_min_int_inc 20150930 177亿4000万
ASHAREINCOME.net_profit_excl_min_int_inc 20151231 218亿6500万
ASHAREINCOME.net_profit_excl_min_int_inc 20160331 60亿8600万
ASHAREINCOME.net_profit_excl_min_int_inc 20160630 122亿9200万
ASHAREINCOME.net_profit_excl_min_int_inc 20160930 187亿1900万
ASHAREINCOME.net_profit_excl_min_int_inc 20161231 225亿9900万
ASHAREINCOME.net_profit_excl_min_int_inc 20170331 62亿1400万
ASHAREINCOME.net_profit_excl_min_int_inc 20170630 125亿5400万
ASHAREINCOME.net_profit_excl_min_int_inc 20170930 191亿5300万
ASHAREINCOME.net_profit_excl_min_int_inc 20171231 231亿8900万
ASHAREINCOME.net_profit_excl_min_int_inc 20180331 65亿9500万
ASHAREINCOME.net_profit_excl_min_int_inc 20180630 133亿7200万
ASHAREINCOME.net_profit_excl_min_int_inc 20180930 204亿5600万
ASHAREINCOME.net_profit_excl_min_int_inc 20181231 248亿1800万
ASHAREINCOME.net_profit_excl_min_int_inc 20190331 74亿4600万
ASHAREINCOME.net_profit_excl_min_int_inc 20190630 154亿0300万
ASHAREINCOME.net_profit_excl_min_int_inc 20190930 236亿2100万
ASHAREINCOME.net_profit_excl_min_int_inc 20191231 281亿9500万
ASHAREINCOME.net_profit_excl_min_int_inc 20200331 85亿4800万
ASHAREINCOME.net_profit_excl_min_int_inc 20200630 136亿7800万
ASHAREINCOME.net_profit_excl_min_int_inc 20200930 223亿9800万
ASHAREINCOME.net_profit_excl_min_int_inc 20201231 289亿2800万
ASHAREINCOME.net_profit_excl_min_int_inc 20210331 101亿3200万
ASHAREINCOME.net_profit_excl_min_int_inc 20210630 175亿8300万
ASHAREINCOME.net_profit_excl_min_int_inc 20210930 291亿3500万
ASHAREINCOME.net_profit_excl_min_int_inc 20211231 363亿3600万
ASHAREINCOME.net_profit_excl_min_int_inc 20220331 128亿5000万
ASHAREINCOME.net_profit_excl_min_int_inc 20220630 220亿8800万
ASHAREINCOME.net_profit_excl_min_int_inc 20220930 366亿5900万
ASHAREINCOME.net_profit_excl_min_int_inc 20221231 455亿1600万
ASHAREINCOME.net_profit_excl_min_int_inc 20230331 146亿0200万
ASHAREINCOME.net_profit_excl_min_int_inc 20230630 253亿8700万
ASHAREINCOME.net_profit_excl_min_int_inc 20230930 396亿3500万
----------------------
ASHAREINCOME.revenue 20150331 206亿7100万
ASHAREINCOME.revenue 20150630 465亿7500万
ASHAREINCOME.revenue 20150930 711亿5200万
ASHAREINCOME.revenue 20151231 961亿6300万
ASHAREINCOME.revenue 20160331 275亿3200万
ASHAREINCOME.revenue 20160630 547亿6900万
ASHAREINCOME.revenue 20160930 819亿6800万
ASHAREINCOME.revenue 20161231 1077亿1500万
ASHAREINCOME.revenue 20170331 277亿2600万
ASHAREINCOME.revenue 20170630 540亿6900万
ASHAREINCOME.revenue 20170930 798亿3200万
ASHAREINCOME.revenue 20171231 1057亿8600万
ASHAREINCOME.revenue 20180331 280亿2600万
ASHAREINCOME.revenue 20180630 572亿4100万
ASHAREINCOME.revenue 20180930 866亿6400万
ASHAREINCOME.revenue 20181231 1167亿1600万
ASHAREINCOME.revenue 20190331 324亿7600万
ASHAREINCOME.revenue 20190630 678亿2900万
ASHAREINCOME.revenue 20190930 1029亿5800万
ASHAREINCOME.revenue 20191231 1379亿5800万
ASHAREINCOME.revenue 20200331 379亿2600万
ASHAREINCOME.revenue 20200630 783亿2800万
ASHAREINCOME.revenue 20200930 1165亿6400万
ASHAREINCOME.revenue 20201231 1535亿4200万
ASHAREINCOME.revenue 20210331 417亿8800万
ASHAREINCOME.revenue 20210630 846亿8000万
ASHAREINCOME.revenue 20210930 1271亿9000万
ASHAREINCOME.revenue 20211231 1693亿8300万
ASHAREINCOME.revenue 20220331 462亿0700万
ASHAREINCOME.revenue 20220630 920亿2200万
ASHAREINCOME.revenue 20220930 1382亿6500万
ASHAREINCOME.revenue 20221231 1798亿9500万
ASHAREINCOME.revenue 20230331 450亿9800万
ASHAREINCOME.revenue 20230630 886亿1000万
ASHAREINCOME.revenue 20230930 1276亿3400万
----------------------
----------------------


```

###### #ContextInfo.get_last_volume - 获取最新流通股本

原型

```python
ContextInfo.get_last_volume(stockcode)

```

释义

获取最新流通股本

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | 标的名称，必须是 'stock.market' 形式 |

返回值

int类型值,代表流通股本数量

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	data = C.get_last_volume("000001.SZ")
	print(data)

```

```python
19405546950

```

###### #ContextInfo.get_total_share - 获取总股数

原型

```python
ContextInfo.get_total_share(stockcode)

```

释义

获取总股数

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | 股票代码，缺省值 ''，默认为当前图代码, 如：'600000.SH' |

返回值

int:总股数

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	data = C.get_total_share('600000.SH')
	print(data)

```

```python
29352176396

```

###### #财务数据字段表

#### #资产负债表 (ASHAREBALANCESHEET)

| 中文字段 | 迅投字段 |
| --- | --- |
| 应收利息 | int_rcv |
| 可供出售金融资产 | fin_assets_avail_for_sale |
| 持有至到期投资 | held_to_mty_invest |
| 长期股权投资 | long_term_eqy_invest |
| 固定资产 | fix_assets |
| 无形资产 | intang_assets |
| 递延所得税资产 | deferred_tax_assets |
| 资产总计 | tot_assets |
| 交易性金融负债 | tradable_fin_liab |
| 应付职工薪酬 | empl_ben_payable |
| 应交税费 | taxes_surcharges_payable |
| 应付利息 | int_payable |
| 应付债券 | bonds_payable |
| 递延所得税负债 | deferred_tax_liab |
| 负债合计 | tot_liab |
| 实收资本(或股本) | cap_stk |
| 资本公积金 | cap_rsrv |
| 盈余公积金 | surplus_rsrv |
| 未分配利润 | undistributed_profit |
| 归属于母公司股东权益合计 | tot_shrhldr_eqy_excl_min_int |
| 少数股东权益 | minority_int |
| 负债和股东权益总计 | tot_liab_shrhldr_eqy |
| 所有者权益合计 | total_equity |
| 货币资金 | cash_equivalents |
| 应收票据 | bill_receivable |
| 应收账款 | account_receivable |
| 预付账款 | advance_payment |
| 其他应收款 | other_receivable |
| 其他流动资产 | other_current_assets |
| 流动资产合计 | total_current_assets |
| 存货 | inventories |
| 在建工程 | constru_in_process |
| 工程物资 | construction_materials |
| 长期待摊费用 | long_deferred_expense |
| 非流动资产合计 | total_non_current_assets |
| 短期借款 | shortterm_loan |
| 应付股利 | dividend_payable |
| 其他应付款 | other_payable |
| 一年内到期的非流动负债 | non_current_liability_in_one_year |
| 其他流动负债 | other_current_liability |
| 长期应付款 | longterm_account_payable |
| 应付账款 | accounts_payable |
| 预收账款 | advance_peceipts |
| 流动负债合计 | total_current_liability |
| 应付票据 | notes_payable |
| 长期借款 | long_term_loans |
| 专项应付款 | grants_received |
| 其他非流动负债 | other_non_current_liabilities |
| 非流动负债合计 | non_current_liabilities |
| 专项储备 | specific_reserves |
| 商誉 | goodwill |
| 报告截止日 | m_timetag |
| 公告日 | m_anntime |

#### #利润表 (ASHAREINCOME)

| 中文字段 | 迅投字段 |
| --- | --- |
| 投资收益 | plus_net_invest_inc |
| 联营企业和合营企业的投资收益 | incl_inc_invest_assoc_jv_entp |
| 营业税金及附加 | less_taxes_surcharges_ops |
| 营业总收入 | revenue |
| 营业总成本 | total_operating_cost |
| 营业收入 | revenue_inc |
| 营业成本 | total_expense |
| 资产减值损失 | less_impair_loss_assets |
| 营业利润 | oper_profit |
| 营业外收入 | plus_non_oper_rev |
| 营业外支出 | less_non_oper_exp |
| 利润总额 | tot_profit |
| 所得税 | inc_tax |
| 净利润 | net_profit_incl_min_int_inc |
| 归母净利润 | net_profit_excl_min_int_inc |
| 管理费用 | less_gerl_admin_exp |
| 销售费用 | sale_expense |
| 财务费用 | financial_expense |
| 综合收益总额 | total_income |
| 归属于少数股东的综合收益总额 | total_income_minority |
| 公允价值变动收益 | change_income_fair_value |
| 已赚保费 | earned_premium |
| 报告截止日 | m_timetag |
| 公告日 | m_anntime |

#### #现金流量表 (ASHARECASHFLOW)

| 中文字段 | 迅投字段 |
| --- | --- |
| 收到其他与经营活动有关的现金 | other_cash_recp_ral_oper_act |
| 经营活动现金流入小计 | stot_cash_inflows_oper_act |
| 支付给职工以及为职工支付的现金 | cash_pay_beh_empl |
| 支付的各项税费 | pay_all_typ_tax |
| 支付其他与经营活动有关的现金 | other_cash_pay_ral_oper_act |
| 经营活动现金流出小计 | stot_cash_outflows_oper_act |
| 经营活动产生的现金流量净额 | net_cash_flows_oper_act |
| 取得投资收益所收到的现金 | cash_recp_return_invest |
| 处置固定资产、无形资产和其他长期投资收到的现金 | net_cash_recp_disp_fiolta |
| 投资活动现金流入小计 | stot_cash_inflows_inv_act |
| 投资支付的现金 | cash_paid_invest |
| 购建固定资产、无形资产和其他长期投资支付的现金 | cash_pay_acq_const_fiolta |
| 支付其他与投资的现金 | other_cash_pay_ral_inv_act |
| 投资活动产生的现金流出小计 | stot_cash_outflows_inv_act |
| 投资活动产生的现金流量净额 | net_cash_flows_inv_act |
| 吸收投资收到的现金 | cash_recp_cap_contrib |
| 取得借款收到的现金 | cash_recp_borrow |
| 收到其他与筹资活动有关的现金 | other_cash_recp_ral_fnc_act |
| 筹资活动现金流入小计 | stot_cash_inflows_fnc_act |
| 偿还债务支付现金 | cash_prepay_amt_borr |
| 分配股利、利润或偿付利息支付的现金 | cash_pay_dist_dpcp_int_exp |
| 支付其他与筹资的现金 | other_cash_pay_ral_fnc_act |
| 筹资活动现金流出小计 | stot_cash_outflows_fnc_act |
| 筹资活动产生的现金流量净额 | net_cash_flows_fnc_act |
| 汇率变动对现金的影响 | eff_fx_flu_cash |
| 现金及现金等价物净增加额 | net_incr_cash_cash_equ |
| 销售商品、提供劳务收到的现金 | goods_sale_and_service_render_cash |
| 收到的税费与返还 | tax_levy_refund |
| 购买商品、接受劳务支付的现金 | goods_and_services_cash_paid |
| 处置子公司及其他收到的现金 | net_cash_deal_subcompany |
| 其中子公司吸收现金 | cash_from_mino_s_invest_sub |
| 处置固定资产、无形资产和其他长期资产支付的现金净额 | fix_intan_other_asset_dispo_cash_payment |
| 报告截止日 | m_timetag |
| 公告日 | m_anntime |

#### #股本表 (CAPITALSTRUCTURE)

| 中文字段 | 迅投字段 |
| --- | --- |
| 总股本 | total_capital |
| 已上市流通A股 | circulating_capital |
| 自由流通股本 | free_float_capital（旧版本为freeFloatCapital） |
| 限售流通股份 | restrict_circulating_capital |
| 变动日期 | m_timetag |
| 公告日 | m_anntime |

#### #主要指标 (PERSHAREINDEX)

| 中文字段 | 迅投字段 |
| --- | --- |
| 每股经营活动现金流量 | s_fa_ocfps |
| 每股净资产 | s_fa_bps |
| 基本每股收益 | s_fa_eps_basic |
| 稀释每股收益 | s_fa_eps_diluted |
| 每股未分配利润 | s_fa_undistributedps |
| 每股资本公积金 | s_fa_surpluscapitalps |
| 扣非每股收益 | adjusted_earnings_per_share |
| 净资产收益率 | du_return_on_equity |
| 销售毛利率 | sales_gross_profit |
| 主营收入同比增长 | inc_revenue_rate |
| 净利润同比增长 | du_profit_rate |
| 归属于母公司所有者的净利润同比增长 | inc_net_profit_rate |
| 扣非净利润同比增长 | adjusted_net_profit_rate |
| 营业总收入滚动环比增长 | inc_total_revenue_annual |
| 归属净利润滚动环比增长 | inc_net_profit_to_shareholders_annual |
| 扣非净利润滚动环比增长 | adjusted_profit_to_profit_annual |
| 加权净资产收益率 | equity_roe |
| 摊薄净资产收益率 | net_roe |
| 摊薄总资产收益率 | total_roe |
| 毛利率 | gross_profit |
| 净利率 | net_profit |
| 实际税率 | actual_tax_rate |
| 预收款营业收入 | pre_pay_operate_income |
| 销售现金流营业收入 | sales_cash_flow |
| 资产负债比率 | gear_ratio |
| 存货周转率 | inventory_turnover |

#### #十大股东/十大流通股东 (TOP10HOLDER/TOP10FLOWHOLDER)

提示

对于公告内披露的十大股东数量大于10条的，我们会保留原始数据，以保持和公司公告信息一致

| 中文字段 | 迅投字段 |
| --- | --- |
| 公告日期 | declareDate |
| 截止日期 | endDate |
| 股东名称 | name |
| 股东类型 | type |
| 持股数量 | quantity |
| 变动原因 | reason |
| 持股比例 | ratio |
| 股份性质 | nature |
| 持股排名 | rank |

#### #股东数 (SHAREHOLDER)

| 中文字段 | 迅投字段 |
| --- | --- |
| 公告日期 | declareDate |
| 截止日期 | endDate |
| 股东总数 | shareholder |
| A股东户数 | shareholderA |
| B股东户数 | shareholderB |
| H股东户数 | shareholderH |
| 已流通股东户数 | shareholderFloat |
| 未流通股东户数 | shareholderOther |

##### #获取合约信息

###### #ContextInfo.get_instrument_detail - 根据代码获取合约详细信息

提示

旧版本客户端中，函数名为ContextInfo.get_instrumentdetail；不支持iscomplete参数

原型

```python

ContextInfo.get_instrument_detail(stockcode,iscomplete = Fasle)


```

释义

根据代码获取合约详细信息

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | 标的名称，必须是 'stock.market' 形式 |
| iscomplete | bool | 是否获取全部字段，默认为False |

返回值

根据stockcode返回一个dict。该字典数据key值有：

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| ExchangeID | string | 合约市场代码 |
| InstrumentID | string | 合约代码 |
| InstrumentName | string | 合约名称 |
| ProductID | string | 合约的品种ID(期货) |
| ProductName | string | 合约的品种名称(期货) |
| ProductType | int | 合约的类型, 默认-1,枚举值可参考下方说明 |
| ExchangeCode | string | 交易所代码 |
| UniCode | string | 统一规则代码 |
| CreateDate | str | 创建日期 |
| OpenDate | str | 上市日期（特殊值情况见表末） |
| ExpireDate | int | 退市日或者到期日（特殊值情况见表末） |
| PreClose | float | 前收盘价格 |
| SettlementPrice | float | 前结算价格 |
| UpStopPrice | float | 当日涨停价 |
| DownStopPrice | float | 当日跌停价 |
| FloatVolume | float | 流通股本（单位：股。注意，部分低等级客户端中此字段为FloatVolumn） |
| TotalVolume | float | 总股本（单位：股。注意，部分低等级客户端中此字段为FloatVolumn） |
| LongMarginRatio | float | 多头保证金率 |
| ShortMarginRatio | float | 空头保证金率 |
| PriceTick | float | 最小价格变动单位 |
| VolumeMultiple | int | 合约乘数(对期货以外的品种，默认是1) |
| MainContract | int | 主力合约标记，1、2、3分别表示第一主力合约，第二主力合约，第三主力合约 |
| LastVolume | int | 昨日持仓量 |
| InstrumentStatus | int | 合约停牌状态(<=0:正常交易（-1:复牌）;>=1停牌天数;) |
| IsTrading | bool | 合约是否可交易 |
| IsRecent | bool | 是否是近月合约 |
| ChargeType | int | 期货和期权手续费方式 |
| ChargeOpen | float | 开仓手续费(率) |
| ChargeClose | float | 平仓手续费(率) |
| ChargeTodayOpen | float | 开今仓(日内开仓)手续费(率) |
| ChargeTodayClose | float | 平今仓(日内平仓)手续费(率) |
| OptionType | int | 期权类型 |
| OpenInterestMultiple | int | 交割月持仓倍数 |

提示

字段OpenDate有以下几种特殊值： 19700101=新股, 19700102=老股东增发, 19700103=新债, 19700104=可转债, 19700105=配股， 19700106=配号 字段ExpireDate为0 或 99999999 时，表示该标的暂无退市日或到期日

字段ProductType对于股票以外的品种，有以下几种值

国内期货市场：1-期货 2-期权(DF SF ZF INE GF) 3-组合套利 4-即期 5-期转现 6-期权(IF) 7-结算价交易(tas)

**沪深股票期权市场：**0-认购 1-认沽

外盘：1-100：期货， 101-200：现货, 201-300:股票相关 1：股指期货 2：能源期货 3：农业期货 4：金属期货 5：利率期货 6：汇率期货 7：数字货币期货 99：自定义合约期货 107：数字货币现货 201：股票 202：GDR 203：ETF 204：ETN 300：其他

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	data = C.get_instrumentdetail("000001.SZ")
	print(data)

```

```python
{'ExchangeID': 'SZ', 'InstrumentID': '000001', 'InstrumentName': '平安银行', 'ProductID': None, 'ProductName': None, 'CreateDate': 0, 'OpenDate': 19910403, 'ExpireDate': 99999999, 'PreClose': 10.69, 'SettlementPrice': 10.69, 'UpStopPrice': 11.76, 'DownStopPrice': 9.62, 'FloatVolumn': 19405546950.0, 'TotalVolumn': 19405918198.0, 'LongMarginRatio': None, 'ShortMarginRatio': None, 'PriceTick': 0.01, 'VolumeMultiple': 1, 'MainContract': None, 'LastVolume': None, 'InstrumentStatus': 0, 'IsTrading': None, 'IsRecent': None}


```

###### #get_st_status - 获取历史st状态

提示

本函数需要下载历史ST数据(过期合约K线),可通过界面端数据管理 - 过期合约数据下载

原型

```python
get_st_status(stockcode)

```

释义

获取历史st状态

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | 股票代码，如000004.SZ（可为空，为空时取主图代码） |

返回值

st范围字典 格式 {'ST': [['20210520', '20380119']], '*ST': [['20070427', '20080618'], ['20200611', '20210520']]}

示例：

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	print(get_st_status('600599.SH'))

```

```python
{'ST': [['20210520', '20380119']], '*ST': [['20070427', '20080618'], ['20200611', '20210520']]}

```

###### #ContextInfo.get_his_st_data - 获取某只股票ST的历史

提示

本函数需要下载历史ST数据(过期合约K线),可通过界面端数据管理 - 过期合约数据下载

原型

```python
ContextInfo.get_his_st_data(stockcode)

```

释义

获取某只股票ST的历史

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | 股票代码，'stkcode.market'，如'000004.SZ' |

返回值

dict,st历史，key为ST,*ST,PT,历史未ST会返回{}

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	print(C.get_his_st_data('000004.SZ'))

```

```python
{'ST': [['19990427', '20010306'], ['20070525', '20090421'], ['20100531', '20110608'], ['20220506', '20230628']], '*ST': [['20060421', '20070525'], ['20090421', '20100531']]}


```

###### #ContextInfo.get_main_contract - 获取期货主力合约

提示

原型

```python
ContextInfo.get_main_contract(codemarket)
ContextInfo.get_main_contract(codemarket,date="")
ContextInfo.get_main_contract(codemarket,startDate="",endDate="")

```

释义

获取当前期货主力合约

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| codemarket | string | 合约和市场，合约格式为品种名加00，如IF00.IF，zn00.SF |
| startDate | string | 开始日期(可以不写),如20180608 |
| endDate | string | 结束日期(可以不写),如20190608 |

返回值

str，合约代码

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	symbol1 = C.get_main_contract('IF00.IF')# 获取当前主力合约

	symbol2 = C.get_main_contract('IF00.IF',"20190101")# 获取指定日期主力合约

	symbol3 = C.get_main_contract('IF00.IF',"20181101","20190101") # 获取时间段内全部主力合约

	print(symbol1, symbol2)
	print("="*10)
	print(symbol3)

```

```python
IF2312
==========
IF1901
==========
1540137600000    IF1811
1545321600000    IF1901
dtype: object

```

###### #ContextInfo.get_contract_multiplier - 获取合约乘数

原型

```python
ContextInfo.get_contract_multiplier(contractcode)

```

释义

获取合约乘数

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| contractcode | string | 合约代码，格式为 'code.market'，例如 'IF1707.IF' |

返回值int,表示合约乘数

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	multiplier = C.get_contract_multiplier("rb2401.SF")
	print(multiplier)

```

```python
10

```

###### #ContextInfo.get_contract_expire_date - 获取期货合约到期日

原型

```python
ContextInfo.get_contract_expire_date(codemarket)

```

释义

获取期货合约到期日

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| Codemarket | string | 合约和市场,如IF00.IF,zn00.SF |

返回值str，合约到期日

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	data = C.get_contract_expire_date("IF2311.IF")
	# print(type(data))
	print(data)

```

```python
"20231117"

```

###### #ContextInfo.get_his_contract_list - 获取市场已退市合约

原型

```python
ContextInfo.get_his_contract_list(market)

```

释义

获取市场已退市合约，需要手动补充过期合约列表

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| market | string | 市场,SH,SZ,SHO,SZO,IF等 |

返回值

list,合约代码列表

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):

	print(C.get_his_contract_list('SHO')[:30])

```

```python
['10000001.SHO', '10000002.SHO', '10000003.SHO', '10000004.SHO', '10000005.SHO', '10000006.SHO', '10000007.SHO', '10000008.SHO', '10000009.SHO', '10000010.SHO', '10000011.SHO', '10000012.SHO', '10000013.SHO', '10000014.SHO', '10000015.SHO', '10000016.SHO', '10000017.SHO', '10000018.SHO', '10000019.SHO', '10000020.SHO', '10000021.SHO', '10000022.SHO', '10000023.SHO', '10000024.SHO', '10000025.SHO', '10000026.SHO', '10000027.SHO', '10000028.SHO', '10000029.SHO', '10000030.SHO']

```

##### #获取期权信息

###### #ContextInfo.get_option_detail_data - 获取指定期权品种的详细信息

原型

```python
ContextInfo.get_option_detail_data(optioncode)

```

释义

获取指定期权品种的详细信息

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| optioncode | string | 期权代码,如'10001506.SHO',当填写空字符串时候默认为当前主图的期权品种 |

返回值dict,字段如下：

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| ExchangeID | str | 期权市场代码 |
| InstrumentID | str | 期权代码 |
| ProductID | str | 期权标的的产品ID |
| OpenDate | int | 发行日期 |
| ExpireDate | int | 到期日 |
| PreClose | float | 前收价格 |
| SettlementPrice | float | 前结算价格 |
| UpStopPrice | float | 当日涨停价 |
| DownStopPrice | float | 当日跌停价 |
| LongMarginRatio | float | 多头保证金率 |
| ShortMarginRatio | float | 空头保证金率 |
| PriceTick | float | 最小变价单位 |
| VolumeMultiple | int | 合约乘数 |
| MaxMarketOrderVolume | int | 涨跌停价最大下单量 |
| MinMarketOrderVolume | int | 涨跌停价最小下单量 |
| MaxLimitOrderVolume | int | 限价单最大下单量 |
| MinLimitOrderVolume | int | 限价单最小下单量 |
| OptUnit | int | 期权合约单位 |
| MarginUnit | float | 期权单位保证金 |
| OptUndlCode | str | 期权标的证券代码 |
| OptUndlMarket | str | 期权标的证券市场 |
| OptExercisePrice | float | 期权行权价 |
| NeeqExeType | str | 全国股转转让类型 |
| OptUndlRiskFreeRate | float | 期权标的无风险利率 |
| OptUndlHistoryRate | float | 期权标的历史波动率 |
| EndDelivDate | int | 期权行权终止日 |
| optType | str | 期权类型 |

示例

```python
#encoding:gbk
def init(ContextInfo):
  pass

def after_init(ContextInfo):
  print(ContextInfo.get_option_detail_data('10002235.SHO'))

```

```python
{'ExchangeID': 'SHO', 'InstrumentID': '10002235', 'ProductID': '50ETF(510050)', 'OpenDate': 20200123, 'ExpireDate': 20200923, 'PreClose': 0.3199, 'SettlementPrice': 0.322, 'UpStopPrice': 0.6542, 'DownStopPrice': 0.0001, 'LongMarginRatio': 12.0, 'ShortMarginRatio': 7.0, 'PriceTick': 0.0001, 'VolumeMultiple': 10000, 'MaxMarketOrderVolume': 10, 'MinMarketOrderVolume': 1, 'MaxLimitOrderVolume': 50, 'MinLimitOrderVolume': 1, 'OptUnit': 1.7976931348623157e+308, 'MarginUnit': 7206.4, 'OptUndlCode': '510050', 'OptUndlMarket': 'SH', 'OptExercisePrice': 3.0, 'NeeqExeType': 0, 'OptUndlRiskFreeRate': 0.03234, 'OptUndlHistoryRate': 0.283734422522, 'EndDelivDate': 20200923, 'optType': 'CALL'}


```

###### #ContextInfo.get_option_list - 获取指定期权列表

原型

```python
ContextInfo.get_option_list(undl_code,dedate,opttype,isavailable)

```

释义

获取指定期权列表。如获取历史期权，需先下载过期合约列表

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| undl_code | string | 期权标的代码,如'510300.SH' |
| dedate | string | 期权到期月或当前交易日期，"YYYYMM"格式为期权到期月，"YYYYMMDD"格式为获取当前日期交易的期权 |
| opttype | string | 期权类型，默认值为空，"CALL"，"PUT"，为空时认购认沽都取 |
| isavailable | bool | 是否可交易，当dedate的格式为"YYYYMMDD"格式为获取当前日期交易的期权时，isavailable为True时返回当前可用，为False时返回当前和历史可用 |

返回值

list，期权合约列表

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	# 获取到期月份为202101的上交所510300ETF认购合约
	data1=C.get_option_list('510300.SH','202101',"CALL")

	# 获取20210104当天上交所510300ETF可交易的认购合约
	data2=C.get_option_list('510300.SH','20210104',"CALL",True)

	# 获取20210104当天上交所510300ETF已经上市的认购合约(包括退市)
	data3=C.get_option_list('510300.SH','20210104',"CALL",False)

```

```python
['10002931.SHO', '10002932.SHO', '10002933.SHO', '10002934.SHO', '10002935.SHO', '10002936.SHO', '10002937.SHO', '10002938.SHO', '10002939.SHO', '10003031.SHO', '10003093.SHO', '10003117.SHO', '10003125.SHO', '10003126.SHO', '10003127.SHO', '10003128.SHO', '10003129.SHO', '10003130.SHO', '10003131.SHO', '10003132.SHO', '10003133.SHO', '10003197.SHO']


```

```python
['10002743.SHO', '10002744.SHO', '10002745.SHO', '10002746.SHO', '10002747.SHO', '10002748.SHO', '10002749.SHO', '10002750.SHO', '10002751.SHO', '10002763.SHO', '10002764.SHO', '10002769.SHO', '10002877.SHO', '10002878.SHO', '10002879.SHO', '10002880.SHO', '10002881.SHO', '10002882.SHO', '10002883.SHO', '10002884.SHO', '10002885.SHO', '10002897.SHO', '10002903.SHO', '10002905.SHO', '10002931.SHO', '10002932.SHO', '10002933.SHO', '10002934.SHO', '10002935.SHO', '10002936.SHO', '10002937.SHO', '10002938.SHO', '10002939.SHO', '10003031.SHO', '10003033.SHO', '10003035.SHO', '10003063.SHO', '10003064.SHO', '10003065.SHO', '10003066.SHO', '10003067.SHO', '10003068.SHO', '10003069.SHO', '10003070.SHO', '10003071.SHO', '10003081.SHO']


```

```python
['10002117.SHO', '10002118.SHO', '10002119.SHO', '10002120.SHO', '10002121.SHO', '10002122.SHO', '10002123.SHO', '10002124.SHO', '10002125.SHO', '10002135.SHO', '10002136.SHO', '10002137.SHO', '10002138.SHO', '10002139.SHO', '10002140.SHO', '10002141.SHO', '10002142.SHO', '10002143.SHO', '10002153.SHO', '10002154.SHO', '10002155.SHO', '10002156.SHO', '10002157.SHO', '10002158.SHO', '10002159.SHO', '10002160.SHO', '10002161.SHO', '10002171.SHO', '10002172.SHO', '10002173.SHO', '10002174.SHO', '10002175.SHO', '10002176.SHO', '10002177.SHO', '10002178.SHO', '10002179.SHO', '10002215.SHO', '10002217.SHO', '10002219.SHO', '10002221.SHO', '10002223.SHO', '10002225.SHO', '10002227.SHO', '10002229.SHO', '10002249.SHO', '10002250.SHO', '10002251.SHO', '10002252.SHO', '10002253.SHO', '10002254.SHO', '10002255.SHO', '10002256.SHO', '10002257.SHO', '10002271.SHO', '10002309.SHO', '10002310.SHO', '10002311.SHO', '10002315.SHO', '10002316.SHO', '10002317.SHO', '10002321.SHO', '10002322.SHO', '10002323.SHO', '10002327.SHO', '10002328.SHO', '10002329.SHO', '10002351.SHO', '10002352.SHO', '10002353.SHO', '10002354.SHO', '10002355.SHO', '10002356.SHO', '10002357.SHO', '10002358.SHO', '10002359.SHO', '10002373.SHO', '10002374.SHO', '10002381.SHO', '10002383.SHO', '10002389.SHO', '10002390.SHO', '10002409.SHO', '10002411.SHO', '10002413.SHO', '10002415.SHO', '10002425.SHO', '10002427.SHO', '10002429.SHO', '10002431.SHO', '10002451.SHO', '10002452.SHO', '10002453.SHO', '10002454.SHO', '10002455.SHO', '10002456.SHO', '10002457.SHO', '10002458.SHO', '10002459.SHO', '10002473.SHO', '10002495.SHO', '10002496.SHO', '10002497.SHO', '10002498.SHO', '10002499.SHO', '10002500.SHO', '10002501.SHO', '10002502.SHO', '10002503.SHO', '10002519.SHO', '10002521.SHO', '10002523.SHO', '10002525.SHO', '10002545.SHO', '10002546.SHO', '10002547.SHO', '10002548.SHO', '10002549.SHO', '10002550.SHO', '10002551.SHO', '10002552.SHO', '10002553.SHO', '10002563.SHO', '10002567.SHO', '10002573.SHO', '10002575.SHO', '10002581.SHO', '10002583.SHO', '10002603.SHO', '10002604.SHO', '10002605.SHO', '10002606.SHO', '10002607.SHO', '10002608.SHO', '10002609.SHO', '10002610.SHO', '10002611.SHO', '10002621.SHO', '10002629.SHO', '10002631.SHO', '10002633.SHO', '10002635.SHO', '10002645.SHO', '10002647.SHO', '10002649.SHO', '10002651.SHO', '10002661.SHO', '10002663.SHO', '10002665.SHO', '10002667.SHO', '10002693.SHO', '10002694.SHO', '10002695.SHO', '10002699.SHO', '10002700.SHO', '10002701.SHO', '10002705.SHO', '10002706.SHO', '10002707.SHO', '10002711.SHO', '10002712.SHO', '10002713.SHO', '10002717.SHO', '10002719.SHO', '10002721.SHO', '10002723.SHO', '10002743.SHO', '10002744.SHO', '10002745.SHO', '10002746.SHO', '10002747.SHO', '10002748.SHO', '10002749.SHO', '10002750.SHO', '10002751.SHO', '10002763.SHO', '10002764.SHO', '10002769.SHO', '10002789.SHO', '10002790.SHO', '10002791.SHO', '10002792.SHO', '10002793.SHO', '10002794.SHO', '10002795.SHO', '10002796.SHO', '10002797.SHO', '10002809.SHO', '10002811.SHO', '10002813.SHO', '10002833.SHO', '10002834.SHO', '10002835.SHO', '10002836.SHO', '10002837.SHO', '10002838.SHO', '10002839.SHO', '10002840.SHO', '10002841.SHO', '10002851.SHO', '10002855.SHO', '10002856.SHO', '10002877.SHO', '10002878.SHO', '10002879.SHO', '10002880.SHO', '10002881.SHO', '10002882.SHO', '10002883.SHO', '10002884.SHO', '10002885.SHO', '10002897.SHO', '10002899.SHO', '10002901.SHO', '10002903.SHO', '10002905.SHO', '10002931.SHO', '10002932.SHO', '10002933.SHO', '10002934.SHO', '10002935.SHO', '10002936.SHO', '10002937.SHO', '10002938.SHO', '10002939.SHO', '10003029.SHO', '10003031.SHO', '10003033.SHO', '10003035.SHO', '10003063.SHO', '10003064.SHO', '10003065.SHO', '10003066.SHO', '10003067.SHO', '10003068.SHO', '10003069.SHO', '10003070.SHO', '10003071.SHO', '10003081.SHO']


```

###### #ContextInfo.get_option_undl_data - 获取指定期权标的对应的期权品种列表

原型

```python
ContextInfo.get_option_undl_data(undl_code_ref)

```

释义

获取指定期权标的对应的期权品种列表

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| undl_code_ref | string | 期权标的代码,如'510300.SH'，传空字符串时获取全部标的数据 |

返回值

指定期权标的代码时返回对应该标的的期权合约列表list

期权标的代码为空字符串时返回全部标的对应的品种列表的字典dict

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):

	print(C.get_option_undl_data('510300.SH')[:30])

```

```python
['10005347.SHO', '10005348.SHO', '10005349.SHO', '10005350.SHO', '10005351.SHO', '10005352.SHO', '10005353.SHO', '10005354.SHO', '10005355.SHO', '10005356.SHO', '10005357.SHO', '10005358.SHO', '10005359.SHO', '10005360.SHO', '10005361.SHO', '10005362.SHO', '10005363.SHO', '10005364.SHO', '10005387.SHO', '10005388.SHO', '10005391.SHO', '10005392.SHO', '10005467.SHO', '10005468.SHO', '10005783.SHO', '10005784.SHO', '10005785.SHO', '10005786.SHO', '10005787.SHO', '10005788.SHO']


```

###### #ContextInfo.bsm_price - 基于BS模型计算欧式期权理论价格

原型

```python
ContextInfo.bsm_price(optionType,objectPrices,strikePrice,riskFree,sigma,days,dividend)

```

释义

基于Black-Scholes-Merton模型，输入期权标的价格、期权行权价、无风险利率、期权标的年化波动率、剩余天数、标的分红率、计算期权的理论价格

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| optionType | str | 期权类型，认购：'C'，认沽：'P' |
| objectPrices | float | 期权标的价格，可以是价格列表或者单个价格 |
| strikePrice | float | 期权行权价 |
| riskFree | float | 无风险收益率 |
| sigma | float | 标的波动率 |
| days | int | 剩余天数 |
| dividend | float | 分红率 |

返回

提示

```python
#encoding:gbk
import numpy as np


def init(ContextInfo):
  pass

def after_init(ContextInfo):
  object_prices=list(np.arange(3,4,0.01));
  #计算剩余15天的行权价3.5的认购期权,在无风险利率3%,分红率为0,标的年化波动率为23%时标的价格从3元到4元变动过程中期权理论价格序列
  prices=ContextInfo.bsm_price('C',object_prices,3.5,0.03,0.23,15,0)
  print(prices)
  #计算剩余15天的行权价3.5的认购期权,在无风险利率3%,分红率为0,标的年化波动率为23%时标的价格为3.51元的平值期权的理论价格
  price=ContextInfo.bsm_price('C',3.51,3.5,0.03,0.23,15,0)
  print(price)


```

```python
#### 计算剩余15天的行权价3.5的认购期权,在无风险利率3%,分红率为0,标的年化波动率为23%时标的价格从3元到4元变动过程中期权理论价格序列
[0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0002, 0.0002, 0.0002, 0.0003, 0.0004, 0.0005, 0.0006, 0.0007, 0.0008, 0.001, 0.0012, 0.0015, 0.0017, 0.0021, 0.0025, 0.0029, 0.0034, 0.004, 0.0046, 0.0054, 0.0062, 0.0072, 0.0082, 0.0094, 0.0108, 0.0122, 0.0138, 0.0156, 0.0176, 0.0197, 0.022, 0.0246, 0.0273, 0.0302, 0.0334, 0.0368, 0.0404, 0.0443, 0.0484, 0.0527, 0.0573, 0.0621, 0.0672, 0.0725, 0.0781, 0.0839, 0.0899, 0.0962, 0.1027, 0.1094, 0.1163, 0.1235, 0.1308, 0.1383, 0.146, 0.1539, 0.162, 0.1702, 0.1785, 0.1871, 0.1957, 0.2044, 0.2133, 0.2223, 0.2314, 0.2405, 0.2498, 0.2591, 0.2685, 0.278, 0.2875, 0.2971, 0.3067, 0.3164, 0.3261, 0.3359, 0.3456, 0.3554, 0.3653, 0.3751, 0.385, 0.3949, 0.4048, 0.4147, 0.4246, 0.4346, 0.4445, 0.4545, 0.4644, 0.4744, 0.4844, 0.4944]
#### 计算剩余15天的行权价3.5的认购期权,在无风险利率3%,分红率为0,标的年化波动率为23%时标的价格为3.51元的平值期权的理论价格
0.0725


```

###### #ContextInfo.bsm_iv - 基于BS模型计算欧式期权隐含波动率

原型

```python
ContextInfo.bsm_iv(optionType,objectPrices,strikePrice,optionPrice,riskFree,days,dividend)


```

释义基于Black-Scholes-Merton模型,输入期权标的价格、期权行权价、期权现价、无风险利率、剩余天数、标的分红率,计算期权的隐含波动率

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| optionType | str | 期权类型，认购：'C'，认沽：'P' |
| objectPrices | float | 期权标的价格，可以是价格列表或者单个价格 |
| strikePrice | float | 期权行权价 |
| riskFree | float | 无风险收益率 |
| sigma | float | 标的波动率 |
| days | int | 剩余天数 |
| dividend | float | 分红率 |

返回

double

```python
#encoding:gbk
import numpy as np

def init(ContextInfo):
    pass

def after_init(ContextInfo):
    # 计算剩余15天的行权价3.5的认购期权,在无风险利率3%,分红率为0时,标的现价3.51元,期权价格0.0725元时的隐含波动率
    iv=ContextInfo.bsm_iv('C',3.51,3.5,0.0725,0.03,15)
    print(iv)

```

```python
    0.2299

```

##### #获取除复权信息

###### #ContextInfo.get_divid_factors - 获取除权除息日和复权因子

原型

```python
ContextInfo.get_divid_factors(stock.market)

```

释义

获取除权除息日和复权因子

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stock.market | string | 股票代码.市场代码，如 '600000.SH' |

返回值

dict

key:时间戳，

value:list[每股红利,每股送转,每股转赠,配股,配股价,是否股改,复权系数]

输入除权除息日非法时候返回空dict，合法时返回输入日期的对应的dict，不输入时返回查询股票的所有除权除息日及对应dict

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	Result = C.get_divid_factors('600000.SH')
	print(Result)

```

```python
{962812800000: [0.15, 0.0, 0.0, 0.0, 0.0, 0, 1.006501], 1029945600000: [0.2, 0.0, 0.5, 0.0, 0.0, 0, 1.5169], 1056297600000: [0.1, 0.0, 0.0, 0.0, 0.0, 0, 1.008361], 1084982400000: [0.11, 0.0, 0.0, 0.0, 0.0, 0, 1.011853], 1115827200000: [0.12, 0.0, 0.0, 0.0, 0.0, 0, 1.017291], 1147363200000: [0.0, 0.3, 0.0, 0.0, 0.0, 1, 1.3], 1148486400000: [0.13, 0.0, 0.0, 0.0, 0.0, 0, 1.013171], 1184688000000: [0.15, 0.0, 0.0, 0.0, 0.0, 0, 1.004145], 1208966400000: [0.16, 0.3, 0.0, 0.0, 0.0, 0, 1.306069], 1244476800000: [0.23, 0.4, 0.0, 0.0, 0.0, 0, 1.4103269999999999], 1276099200000: [0.15, 0.3, 0.0, 0.0, 0.0, 0, 1.310198], 1307030400000: [0.16, 0.3, 0.0, 0.0, 0.0, 0, 1.315737], 1340640000000: [0.3, 0.0, 0.0, 0.0, 0.0, 0, 1.037267], 1370188800000: [0.55, 0.0, 0.0, 0.0, 0.0, 0, 1.055443], 1403539200000: [0.66, 0.0, 0.0, 0.0, 0.0, 0, 1.0733329999999999], 1434988800000: [0.757, 0.0, 0.0, 0.0, 0.0, 0, 1.046597], 1466611200000: [0.515, 0.0, 0.1, 0.0, 0.0, 0, 1.132278], 1495641600000: [0.2, 0.0, 0.3, 0.0, 0.0, 0, 1.316595], 1531411200000: [0.1, 0.0, 0.0, 0.0, 0.0, 0, 1.010559], 1560182400000: [0.35, 0.0, 0.0, 0.0, 0.0, 0, 1.031083], 1595433600000: [0.6, 0.0, 0.0, 0.0, 0.0, 0, 1.054446], 1626796800000: [0.48, 0.0, 0.0, 0.0, 0.0, 0, 1.050473], 1658332800000: [0.41, 0.0, 0.0, 0.0, 0.0, 0, 1.055555], 1689868800000: [0.32, 0.0, 0.0, 0.0, 0.0, 0, 1.04507]}

```

##### #获取指数权重

###### #ContextInfo.get_weight_in_index - 获取某只股票在某指数中的绝对权重

原型

```python
ContextInfo.get_weight_in_index(indexcode, stockcode)

```

释义

获取某只股票在某指数中的绝对权重

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| indexcode | string | 指数代码，格式为 'stockcode.market'，例如 '000300.SH' |
| stockcode | string | 股票代码，格式为 'stockcode.market'，例如 '600004.SH' |

返回值

float：返回的数值单位是 %，如 1.6134 表示权重是 1.6134%

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	data = C.get_weight_in_index('000300.SH', '000002.SZ')
	print(data)

```

```python
0.438

```

##### #获取成分股信息

###### #ContextInfo.get_stock_list_in_sector - 获取板块成份股

原型

```python
ContextInfo.get_stock_list_in_sector(sectorname, realtime)

```

释义

获取板块成份股，支持客户端左侧板块列表中任意的板块，包括自定义板块

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| sectorname | string | 板块名，如 '沪深300'，'中证500'，'上证50'，'我的自选'等 |
| realtime | 毫秒级时间戳 | 实时数据的毫秒级时间戳 |

返回值

list：内含成份股代码，代码形式为 'stockcode.market'，如 '000002.SZ'

示例

```python
#### coding:gbk
def init(C):
	pass
def handlebar(C):
	print(C.get_stock_list_in_sector('上证50'))

```

```python
['600010.SH', '600028.SH', '600030.SH', '600031.SH', '600036.SH', '600048.SH', '600050.SH', '600089.SH', '600104.SH', '600111.SH', '600196.SH', '600276.SH', '600309.SH', '600406.SH', '600436.SH', '600438.SH', '600519.SH', '600690.SH', '600745.SH', '600809.SH', '600887.SH', '600893.SH', '600900.SH', '600905.SH', '601012.SH', '601066.SH', '601088.SH', '601166.SH', '601225.SH', '601288.SH', '601318.SH', '601390.SH', '601398.SH', '601628.SH', '601633.SH', '601668.SH', '601669.SH', '601728.SH', '601857.SH', '601888.SH', '601899.SH', '601919.SH', '603259.SH', '603260.SH', '603288.SH', '603501.SH', '603799.SH', '603986.SH', '688111.SH', '688599.SH']


```

##### #获取交易日信息

注意

###### #ContextInfo.get_trading_dates - 获取交易日信息

原型

```python
ContextInfo.get_trading_dates(stockcode,start_date,end_date,count,period='1d')

```

释义

ContextInfo.get_trading_dates(stockcode,start_date,end_date,count,period='1d')

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | 股票代码,缺省值''默认为当前图代码，如:'600000.SH' |
| start_date | string | 开始时间，缺省值''为空时不使用，如:'20170101','20170101000000' |
| end_date | string | 结束时间，缺省值''默认为当前bar的时间，如:'20170102','20170102000000' |
| count | int | K线个数，必须大于0，取包括end_date往前的count个K线，但最早不会早于start_date |
| period | string | k线类型,'1d':日线,'1m':分钟线,'3m':三分钟线,'5m':5分钟线,'15m':15分钟线,'30m':30分钟线,'1h':小时线,'1w':周线,'1mon':月线,'1q':季线,'1hy':半年线,'1y':年线 |

返回值

list:K线周期（交易日）列表 period为日线时返回如['20170101','20170102',...]样式 其它返回如['20170101010000','20170102020000',...]样式

示例

```python
#### coding:gbk
def init(C):
	pass
def after_init(C):
    print(C.get_trading_dates('600000.SH','','',30,'1d'))
def handlebar(C):
	pass

```

```python
['20231101', '20231102', '20231103', '20231106', '20231107', '20231108', '20231109', '20231110', '20231113', '20231114', '20231115', '20231116', '20231117', '20231120', '20231121', '20231122', '20231123', '20231124', '20231127', '20231128', '20231129', '20231130', '20231201', '20231204', '20231205', '20231206', '20231207', '20231208', '20231211', '20231212']


```



---

### #opType - 操作类型

**来源**: [https://dict.thinktrader.net/innerApi/enum_constants.html](https://dict.thinktrader.net/innerApi/enum_constants.html)



##### #opType - 操作类型

###### #期货/股指期权/商品期权 - 六键

| 数值 | 描述 |
| --- | --- |
| 0 | 开多 |
| 1 | 平昨多 |
| 2 | 平今多 |
| 3 | 开空 |
| 4 | 平昨空 |
| 5 | 平今空 |

###### #期货/股指期权/商品期权 - 四键

| 数值 | 描述 |
| --- | --- |
| 6 | 平多, 优先平今 |
| 7 | 平多, 优先平昨 |
| 8 | 平空, 优先平今 |
| 9 | 平空, 优先平昨 |

###### #期货/股指期权/商品期权 - 两键

| 数值 | 描述 |
| --- | --- |
| 10 | 卖出, 如有多仓, 优先平仓, 优先平今, 如有余量, 再开空 |
| 11 | 卖出, 如有多仓, 优先平仓, 优先平昨, 如有余量, 再开空 |
| 12 | 买入, 如有空仓, 优先平仓, 优先平今, 如有余量, 再开多 |
| 13 | 买入, 如有空仓, 优先平仓, 优先平昨, 如有余量, 再开多 |
| 14 | 买入, 不优先平仓 |
| 15 | 卖出, 不优先平仓 |

###### #股票/ETF/可转债买卖

| 数值 | 描述 |
| --- | --- |
| 23 | 股票/ETF/可转债买入，或沪港通、深港通股票买入 |
| 24 | 股票/ETF/可转债卖出，或沪港通、深港通股票卖出 |

###### #融资融券

| 数值 | 描述 |
| --- | --- |
| 27 | 融资买入 |
| 28 | 融券卖出 |
| 29 | 买券还券 |
| 30 | 直接还券 |
| 31 | 卖券还款 |
| 32 | 直接还款 |
| 33 | 担保品买入 |
| 34 | 担保品卖出 |

###### #组合交易

| 数值 | 描述 |
| --- | --- |
| 25 | 组合买入，或沪港通、深港通的组合买入 |
| 26 | 组合卖出，或沪港通、深港通的组合卖出 |
| 27 | 融资买入 |
| 28 | 融券卖出 |
| 29 | 买券还券 |
| 31 | 卖券还款 |
| 33 | 担保品买入 |
| 34 | 担保品卖出 |
| 35 | 普通账号一键买卖 |
| 36 | 信用账号一键买卖 |
| 40 | 期货组合开多 |
| 43 | 期货组合开空 |
| 46 | 期货组合平多, 优先平今 |
| 47 | 期货组合平多, 优先平昨 |
| 48 | 期货组合平空, 优先平今 |
| 49 | 期货组合平空, 优先平昨 |

###### #ETF期权交易

| 数值 | 描述 |
| --- | --- |
| 50 | 买入开仓 |
| 51 | 卖出平仓 |
| 52 | 卖出开仓 |
| 53 | 买入平仓 |
| 54 | 备兑开仓 |
| 55 | 备兑平仓 |
| 56 | 认购行权 |
| 57 | 认沽行权 |
| 58 | 证券锁定 |
| 59 | 证券解锁 |

###### #ETF申赎交易

| 数值 | 描述 |
| --- | --- |
| 60 | 申购 |
| 61 | 赎回 |

###### #专项两融

| 数值 | 描述 |
| --- | --- |
| 70 | 专项融资买入 |
| 71 | 专项融券卖出 |
| 72 | 专项买券还券 |
| 73 | 专项直接还券 |
| 74 | 专项卖券还款 |
| 75 | 专项直接还款 |

###### #可转债转股/回售

| 数值 | 描述 |
| --- | --- |
| 80 | 普通账户转股 |
| 81 | 普通账户回售 |
| 82 | 信用账户转股 |
| 83 | 信用账户回售 |

##### #orderType - 下单方式

提示

注意

一、期货不支持 1102 和 1202

二、对所有账号组的操作相当于对账号组里的每个账号做一样的操作，如：

###### #单股交易

| 数值 | 描述 |
| --- | --- |
| 1101 | 单股、单账号、普通、股/手方式下单 |
| 1102 | 单股、单账号、普通、金额（元）方式下单（只支持股票） |
| 1113 | 单股、单账号、总资产、比例 [0 ~ 1] 方式下单 |
| 1123 | 单股、单账号、可用、比例[0 ~ 1]方式下单 |

###### #单股交易（账号组）

| 数值 | 描述 |
| --- | --- |
| 1201 | 单股、账号组（无权重）、普通、股/手方式下单 |
| 1202 | 单股、账号组（无权重）、普通、金额（元）方式下单（只支持股票） |
| 1213 | 单股、账号组（无权重）、总资产、比例 [0 ~ 1] 方式下单 |
| 1223 | 单股、账号组（无权重）、可用、比例 [0 ~ 1] 方式下单 |

###### #组合交易（单账号）

| 数值 | 描述 |
| --- | --- |
| 2101 | 组合、单账号、普通、按组合股票数量（篮子中股票设定的数量）方式下单 > 对应 volume 的单位为篮子的份 |
| 2102 | 组合、单账号、普通、按组合股票权重（篮子中股票设定的权重）方式下单 > 对应 volume 的单位为元 |
| 2103 | 组合、单账号、普通、按账号可用方式下单 > （底层篮子股票怎么分配？答：按可用资金比例后按篮子中股票权重分配，如用户没填权重则按相等权重分配）只对股票篮子支持 |

###### #组合交易（账号组）

| 数值 | 描述 |
| --- | --- |
| 2201 | 组合、账号组（无权重）、普通、按组合股票数量方式下单 |
| 2202 | 组合、账号组（无权重）、普通、按组合股票权重方式下单 |
| 2203 | 组合、账号组（无权重）、普通、按账号可用方式下单只对股票篮子支持 |

##### #prType - 下单选价类型

关于使用市价指令的说明

对于上交所（42,43,44,45）

对于深交所（44,45,46,47,48）

对于北交所(42,43,44,45)

| 数值 | 描述 |
| --- | --- |
| -1 | 无效(只对于algo_passorder起作用) |
| 0 | 卖5价 |
| 1 | 卖4价 |
| 2 | 卖3价 |
| 3 | 卖2价 |
| 4 | 卖1价 |
| 5 | 最新价 |
| 6 | 买1价 |
| 7 | 买2价(组合不支持) |
| 8 | 买3价(组合不支持) |
| 9 | 买4价(组合不支持) |
| 10 | 买5价(组合不支持) |
| 11 | 指定价（只对单股情况支持,对组合交易不支持） |
| 12 | 涨跌停价(对手方最远端价格) |
| 13 | 挂单价(本方一档价格) |
| 14 | 对手价(对方一档价格) |
| 18 | 市价最优价[郑商所][期货] (不支持模拟交易中使用) |
| 19 | 市价即成剩撤[大商所][期货] (不支持模拟交易中使用) |
| 20 | 市价全额成交或撤[大商所][期货] (不支持模拟交易中使用) |
| 21 | 市价最优一档即成剩撤[中金所][期货] (不支持模拟交易中使用) |
| 22 | 市价最优五档即成剩撤[中金所][期货] (不支持模拟交易中使用) |
| 23 | 市价最优一档即成剩转[中金所][期货] (不支持模拟交易中使用) |
| 24 | 市价最优五档即成剩转[中金所][期货] (不支持模拟交易中使用) |
| 26 | 限价即时全部成交否则撤单[上交所[期权]] [深交所[期权]] (不支持模拟交易中使用) |
| 27 | 市价即成剩撤[上交所][期权] (不支持模拟交易中使用) |
| 28 | 市价即全成否则撤[上交所][期权] (不支持模拟交易中使用) |
| 29 | 市价剩转限价[上交所][期权] (不支持模拟交易中使用) |
| 42 | 最优五档即时成交剩余撤销申报[上交所[股票]][北交所[股票]] (不支持模拟交易中使用) |
| 43 | 最优五档即时成交剩转限价申报[上交所[股票]][北交所[股票]] (不支持模拟交易中使用) |
| 44 | 对手方最优价格委托[上交所[股票]][深交所[股票][北交所[股票]][期权]] (不支持模拟交易中使用) |
| 45 | 本方最优价格委托[上交所[股票]][深交所[股票][北交所[股票]][期权]] (不支持模拟交易中使用) |
| 46 | 即时成交剩余撤销委托[深交所][股票][期权] (不支持模拟交易中使用) |
| 47 | 最优五档即时成交剩余撤销委托[深交所][股票][期权] (不支持模拟交易中使用) |
| 48 | 全额成交或撤销委托[深交所][股票][期权] (不支持模拟交易中使用) |
| 49 | 盘后定价 |

##### #volume - 下单数量

提示

根据 orderType 值最后一位确定 volume 的单位

###### #单股下单时

| 数值 | 描述 |
| --- | --- |
| 1 | 股 / 手 （股票: 股，股票期权: 张，期货: 手，可转债: 张，基金：份） |
| 2 | 金额（元） |
| 3 | 比例（%） |

###### #组合下单时

| 数值 | 描述 |
| --- | --- |
| 1 | 按组合股票数量（份） |
| 2 | 按组合股票权重（元） |
| 3 | 按账号可用（%） |

##### #quicktrade - 快速下单

| 数值 | 描述 |
| --- | --- |
| 0 | 否 |
| 1 | 是 |
| 2 | 是 |

提示

passorder是对最后一根K线完全走完后生成的模型信号在下一根K线的第一个 tick 数据来时触发下单交易；

采用quickTrade参数设置为1时，非历史 bar 上执行时（ContextInfo.is_last_bar()为True），只要策略模型中调用到就触发下单交易。

quickTrade参数设置为2时，不判断 bar 状态，只要策略模型中调用到就触发下单交易，历史 bar 上也能触发下单，请谨慎使用。

##### #enum_ - 对象属性状态字段释义

###### #enum_EEntrustBS - 买卖方向

| 变量 | 数值 | 描述 |
| --- | --- | --- |
| ENTRUST_BUY | 48 | 买入，多 |
| ENTRUST_SELL | 49 | 卖出，空 |
| ENTRUST_PLEDGE_IN | 81 | 质押入库 |
| ENTRUST_PLEDGE_OUT | 66 | 质押出库 |

###### #EEntrustSubmitStatus - 报单状态

| 数值 | 描述 |
| --- | --- |
| 48 | 已经提交 |
| 49 | 撤单已经提交 |
| 50 | 修改已经提交 |
| 51 | 已经接受 |
| 52 | 报单已经被拒绝 |
| 53 | 撤单已经被拒绝 |
| 54 | 改单已经被拒绝 |

###### #enum_EEntrustTypes - 委托类型

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| ENTRUST_BUY_SELL | 48 | 买卖 |
| ENTRUST_QUERY | 49 | 查询 |
| ENTRUST_CANCE | 50 | 撤单 |
| ENTRUST_APPEND | 51 | 补单 |
| ENTRUST_COMFIRM | 52 | 确认 |
| ENTRUST_BIG | 53 | 大宗 |
| ENTRUST_FIN | 54 | 融资委托 |
| ENTRUST_SLO | 55 | 融券委托 |
| ENTRUST_CLOSE | 56 | 信用平仓 |
| ENTRUST_CREDIT_NORMAL | 57 | 信用普通委托 |
| ENTRUST_CANCEL_OPEN | 58 | 撤单补单 |
| ENTRUST_TYPE_OPTION_EXERCISE | 59 | 行权 |
| ENTRUST_TYPE_OPTION_SECU_LOCK | 60 | 锁定 |
| ENTRUST_TYPE_OPTION_SECU_UNLOCK | 61 | 解锁 |
| ENTRUST_QUOTATION_REPURCHASE | 62 | 报价回购 |
| ENTRUST_TYPE_OPTION_ABANDON | 63 | 放弃行权 |
| ENTRUST_AGREEMENT_REPURCHASE | 64 | 协议回购 |
| ENTRUST_TYPE_OPTION_COMB_EXERCISE | 65 | 组合行权 |
| ENTRUST_TYPE_OPTION_BUILD_COMB_STRATEGY | 66 | 构建组合策略持仓 |
| ENTRUST_TYPE_OPTION_RELEASE_COMB_STRATEGY | 67 | 解除组合策略持仓 |
| ENTRUST_TYPE_LMT_LOAN | 68 | 转融通出借 |
| ENTRUST_TYPE_LMT_LOAN_DEFER | 69 | 转融通出借展期 |
| ENTRUST_TYPE_LMT_LOAN_FINISH_AHEAD | 70 | 转融通出借提前了结 |
| ENTRUST_CROSS_MARKET_IN | 71 | 跨市场场内 |
| ENTRUST_CROSS_MARKET_OUT | 72 | 跨市场场外 |

###### #enum_EEntrustStatus - 委托状态

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| ENTRUST_STATUS_WAIT_REPORTING | 49 | 待报 |
| ENTRUST_STATUS_REPORTED | 50 | 已报（已报出到柜台，待成交） |
| ENTRUST_STATUS_REPORTED_CANCEL | 51 | 已报待撤（对已报状态的委托撤单吗，等待柜台处理撤单请求） |
| ENTRUST_STATUS_PARTSUCC_CANCEL | 52 | 部成待撤（已报到柜台，已有部分成交，已发出对剩余部分的撤单，待柜台处理撤单请求） |
| ENTRUST_STATUS_PART_CANCEL | 53 | 部撤（已报到柜台，已有部分成交，剩余部分已撤） |
| ENTRUST_STATUS_CANCELED | 54 | 已撤 |
| ENTRUST_STATUS_PART_SUCC | 55 | 部成（已报到柜台，已有部分成交） |
| ENTRUST_STATUS_SUCCEEDED | 56 | 已成 |
| ENTRUST_STATUS_JUNK | 57 | 废单（不符合报单条件，委托被打回，相关信息再委托的废单原因字段查看） |

###### #enum_EHedge_Flag_Type - 投保类型

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| HEDGE_FLAG_SPECULATION | 49 | 投机 |
| HEDGE_FLAG_ARBITRAGE | 50 | 套利 |
| HEDGE_FLAG_HEDGE | 51 | 套保 |

###### #enum_EFutureTradeType - 成交类型

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| FUTRUE_TRADE_TYPE_COMMON | 48 | 普通成交 |
| FUTURE_TRADE_TYPE_OPTIONSEXECUTION | 49 | 期权成交 |
| FUTURE_TRADE_TYPE_OTC | 50 | OTC 成交 |
| FUTURE_TRADE_TYPE_EFPDIRVED | 51 | 期转现衍生成交 |
| FUTURE_TRADE_TYPE_COMBINATION_DERIVED | 52 | 组合衍生成交 |

###### #enum_EBrokerPriceType - 价格类型

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| BROKER_PRICE_ANY | 49 | 市价 |
| BROKER_PRICE_LIMIT | 50 | 限价 |
| BROKER_PRICE_BEST | 51 | 最优价 |
| BROKER_PRICE_PROP_ALLOTMENT | 52 | 配股 |
| BROKER_PRICE_PROP_REFER | 53 | 转托 |
| BROKER_PRICE_PROP_SUBSCRIBE | 54 | 申购 |
| BROKER_PRICE_PROP_BUYBACK | 55 | 回购 |
| BROKER_PRICE_PROP_PLACING | 56 | 配售 |
| BROKER_PRICE_PROP_DECIDE | 57 | 指定 |
| BROKER_PRICE_PROP_EQUITY | 58 | 转股 |
| BROKER_PRICE_PROP_SELLBACK | 59 | 回售 |
| BROKER_PRICE_PROP_DIVIDEND | 60 | 股息 |
| BROKER_PRICE_PROP_SHENZHEN_PLACING | 68 | 深圳配售确认 |
| BROKER_PRICE_PROP_CANCEL_PLACING | 69 | 配售放弃 |
| BROKER_PRICE_PROP_WDZY | 70 | 无冻质押 |
| BROKER_PRICE_PROP_DJZY | 71 | 冻结质押 |
| BROKER_PRICE_PROP_WDJY | 72 | 无冻解押 |
| BROKER_PRICE_PROP_JDJY | 73 | 解冻解押 |
| BROKER_PRICE_PROP_ETF | 81 | ETF申购 |
| BROKER_PRICE_PROP_VOTE | 75 | 投票 |
| BROKER_PRICE_PROP_YYSGYS | 92 | 要约收购预售 |
| BROKER_PRICE_PROP_YSYYJC | 77 | 预售要约解除 |
| BROKER_PRICE_PROP_FUND_DEVIDEND | 78 | 基金设红 |
| BROKER_PRICE_PROP_FUND_ENTRUST | 79 | 基金申赎 |
| BROKER_PRICE_PROP_CROSS_MARKET | 80 | 跨市转托 |
| BROKER_PRICE_PROP_EXERCIS | 83 | 权证行权 |
| BROKER_PRICE_PROP_PEER_PRICE_FIRST | 84 | 对手方最优价格 |
| BROKER_PRICE_PROP_L5_FIRST_LIMITPX | 85 | 最优五档即时成交剩余转限价 |
| BROKER_PRICE_PROP_MIME_PRICE_FIRST | 86 | 本方最优价格 |
| BROKER_PRICE_PROP_INSTBUSI_RESTCANCEL | 87 | 即时成交剩余撤销 |
| BROKER_PRICE_PROP_L5_FIRST_CANCEL | 88 | 最优五档即时成交剩余撤销 |
| BROKER_PRICE_PROP_FULL_REAL_CANCEL | 89 | 全额成交并撤单 |
| BROKER_PRICE_PROP_DIRECT_SECU_REPAY | 101 | 直接还券 |
| BROKER_PRICE_PROP_FUND_CHAIHE | 90 | 基金拆合 |
| BROKER_PRICE_PROP_DEBT_CONVERSION | 91 | 债转股 |
| BROKER_PRICE_BID_LIMIT | 92 | 港股通竞价限价 |
| BROKER_PRICE_ENHANCED_LIMIT | 93 | 港股通增强限价 |
| BROKER_PRICE_RETAIL_LIMIT | 94 | 港股通零股限价 |
| BROKER_PRICE_PROP_INCREASE_SHARE | 'j' | 增发 |
| BROKER_PRICE_PROP_COLLATERAL_TRANSFER | 107 | 担保品划转 |
| BROKER_PRICE_PROP_NEEQ_PRICING | 'w' | 定价（全国股转 - 挂牌公司交易 - 协议转让） |
| BROKER_PRICE_PROP_NEEQ_MATCH_CONFIRM | 'x' | 成交确认（全国股转 - 挂牌公司交易 - 协议转让） |
| BROKER_PRICE_PROP_NEEQ_MUTUAL_MATCH_CONFIRM | 'y' | 互报成交确认（全国股转 - 挂牌公司交易 - 协议转让） |
| BROKER_PRICE_PROP_NEEQ_LIMIT | 'z' | 限价（用于挂牌公司交易 - 做市转让 - 限价买卖和两网及退市交易-限价买卖） |

###### #enum_EOffset_Flag_Type - 操作类型

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| EOFF_THOST_FTDC_OF_INVALID | -1 | 无效操作 |
| EOFF_THOST_FTDC_OF_Open | 48 | 买入，开仓 |
| EOFF_THOST_FTDC_OF_Close | 49 | 卖出，平仓 |
| EOFF_THOST_FTDC_OF_ForceClose | 50 | 强平 |
| EOFF_THOST_FTDC_OF_CloseToday | 51 | 平今 |
| EOFF_THOST_FTDC_OF_CloseYesterday | 52 | 平昨 |
| EOFF_THOST_FTDC_OF_ForceOff | 53 | 强减 |
| EOFF_THOST_FTDC_OF_LocalForceClose | 54 | 本地强平 |
| EOFF_THOST_FTDC_OF_PLEDGE_IN | 81 | 质押入库 |
| EOFF_THOST_FTDC_OF_PLEDGE_OUT | 66 | 质押出库 |
| EOFF_THOST_FTDC_OF_ALLOTMENT | 67 | 股票配股 |

###### #enum_EXTSubjectsStatus - 融资融券状态

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| SUBJECTS_STATUS_NORMAL | 48 | 正常 |
| SUBJECTS_STATUS_PAUSE | 49 | 暂停 |
| SUBJECTS_STATUS_NOT | 50 | 作废 |

###### #enum_EXTCreditFundCtl - 融资交易控制

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| FUND_CTL_ONLY_FIN_BUY | 48 | 只允许融资买入 |
| FUND_CTL_ONLY_SELL_CASH_REPAY | 49 | 只允许卖券还款 |
| FUND_CTL_ALL | 50 | 既允许融资买入又允许卖券还款 |
| FUND_CTL_NONE | 51 | 既不允许融资买入又不允许卖券还款 |

###### #enum_EXTCreditStkCtl - 融券交易控制

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| STK_CTL_ONLY_SLO_SELL | 48 | 只允许融券卖出 |
| STK_CTL_ONLY_BUY_SECU_REPAY | 49 | 只允许买券还券 |
| STK_CTL_ALL | 50 | 既允许融券卖出又允许买券还券 |
| STK_CTL_NONE | 51 | 既不允许融券卖出又不允许买券还券 |

###### #enum_EXTSloTypeQueryMode - 查询类型

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| XT_SLOTYPE_QUERYMODE_NOMARL | 48 | 普通 |
| XT_SLOTYPE_QUERYMODE_SPECIAL | 49 | 专项 |

###### #enum_EXTCompactType - 合约类型

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| COMPACT_TYPE_ALL | 32 | 不限制 |
| COMPACT_TYPE_FIN | 48 | 融资 |
| COMPACT_TYPE_SLO | 49 | 融券 |

###### #enum_EXTCompactStatus - 合约状态

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| COMPACT_STATUS_ALL | 32 | 不限制 |
| COMPACT_STATUS_UNDONE | 48 | 未归还 |
| COMPACT_STATUS_PART_DONE | 49 | 部分归还 |
| COMPACT_STATUS_DONE | 50 | 已归还 |
| COMPACT_STATUS_DONE_BY_SELF | 51 | 自行了结 |
| COMPACT_STATUS_DONE_BY_HAND | 52 | 手工了结 |
| COMPACT_STATUS_NOT_DEBT | 53 | 未形成负债 |
| COMPACT_STATUS_EXPIRY | 54 | 合约已过期 |

###### #enum_EXTCompactBrushSource - 头寸来源

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| XT_COMPACT_BRUSH_SOURCE_ALL | 32 | 不限制 |
| XT_COMPACT_BRUSH_SOURCE_NORMAL | 48 | 普通头寸 |
| XT_COMPACT_BRUSH_SOURCE_SPECIAL | 49 | 专项头寸 |

###### #enum_EXTSpecialAssure - 是否可以用融券资金买入

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| ASSURE_USE_SLO_CASH_DISABLE | 48 | 担保品买入不允许使用融券资金 |
| ASSURE_USE_SLO_CASH_ENABLE | 49 | 担保品买入允许使用融券资金 |

###### #enum_EOperationType - 下单操作类型/主要交易类型

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| OPT_OPEN_LONG | 0 | 开多 |
| OPT_CLOSE_LONG_HISTORY | 1 | 平昨多 |
| OPT_CLOSE_LONG_TODAY | 2 | 平今多 |
| OPT_OPEN_SHORT | 3 | 开空 |
| OPT_CLOSE_SHORT_HISTORY | 4 | 平昨空 |
| OPT_CLOSE_SHORT_TODAY | 5 | 平今空 |
| OPT_CLOSE_LONG_TODAY_FIRST | 6 | 优先平今多 |
| OPT_CLOSE_LONG_HISTORY_FIRST | 7 | 优先平昨多 |
| OPT_CLOSE_SHORT_TODAY_FIRST | 8 | 平空优先平今 |
| OPT_CLOSE_SHORT_HISTORY_FIRST | 9 | 平空优先平昨 |
| OPT_CLOSE_LONG_TODAY_HISTORY_THEN_OPEN_SHORT | 10 | 卖出优先平今 |
| OPT_CLOSE_LONG_HISTORY_TODAY_THEN_OPEN_SHORT | 11 | 卖出优先平昨 |
| OPT_CLOSE_SHORT_TODAY_HISTORY_THEN_OPEN_LONG | 12 | 买入优先平今 |
| OPT_CLOSE_SHORT_HISTORY_TODAY_THEN_OPEN_LONG | 13 | 买入优先平昨 |
| OPT_CLOSE_LONG | 14 | 平多 |
| OPT_CLOSE_SHORT | 15 | 平空 |
| OPT_OPEN | 16 | 开仓 |
| OPT_CLOSE | 17 | 平仓 |
| OPT_BUY | 18 | 买入 |
| OPT_SELL | 19 | 卖出 |
| OPT_FIN_BUY | 20 | 融资买入 |
| OPT_SLO_SELL | 21 | 融券卖出 |
| OPT_BUY_SECU_REPAY | 22 | 买券还券 |
| OPT_DIRECT_SECU_REPAY | 23 | 直接还券 |
| OPT_SELL_CASH_REPAY | 24 | 卖券还款 |
| OPT_DIRECT_CASH_REPAY | 25 | 直接还款 |
| OPT_FUND_SUBSCRIBE | 26 | 基金申购 |
| OPT_FUND_REDEMPTION | 27 | 基金赎回 |
| OPT_FUND_MERGE | 28 | 基金合并 |
| OPT_FUND_SPLIT | 29 | 基金分拆 |
| OPT_PLEDGE_IN | 30 | 质押入库 |
| OPT_PLEDGE_OUT | 31 | 质押出库 |
| OPT_OPTION_BUY_OPEN | 32 | 买入开仓（个股期权交易） |
| OPT_OPTION_SELL_CLOSE | 33 | 卖出平仓（个股期权交易） |
| OPT_OPTION_SELL_OPEN | 34 | 卖出开仓（个股期权交易） |
| OPT_OPTION_BUY_CLOSE | 35 | 买入平仓（个股期权交易） |
| OPT_OPTION_COVERED_OPEN | 36 | 备兑开仓（个股期权交易） |
| OPT_OPTION_COVERED_CLOSE | 37 | 备兑平仓（个股期权交易） |
| OPT_OPTION_CALL_EXERCISE | 38 | 认购行权（个股期权交易） |
| OPT_OPTION_PUT_EXERCISE | 39 | 认沽行权（个股期权交易） |
| OPT_OPTION_SECU_LOCK | 40 | 证券锁定（个股期权交易） |
| OPT_OPTION_SECU_UNLOCK | 41 | 证券解锁（个股期权交易） |
| OPT_N3B_PRICE_BUY | 42 | 协议转让-定价买入 |
| OPT_N3B_PRICE_SELL | 43 | 协议转让-定价卖出 |
| OPT_N3B_CONFIRM_BUY | 44 | 协议转让-成交确认买入 |
| OPT_N3B_CONFIRM_SELL | 45 | 协议转让-成交确认卖出 |
| OPT_N3B_REPORT_CONFIRM_BUY | 46 | 协议转让-互报成交确认买入 |
| OPT_N3B_REPORT_CONFIRM_SELL | 47 | 协议转让-互报成交确认卖出 |
| OPT_N3B_LIMIT_PRICE_BUY | 48 | 全国股转-限价买入 |
| OPT_N3B_LIMIT_PRICE_SELL | 49 | 全国股转-限价卖出 |
| OPT_FUTURE_OPTION_EXERCISE | 50 | 期货期权行权 |
| OPT_CONVERT_BONDS | 51 | 可转债转股 |
| OPT_SELL_BACK_BONDS | 52 | 可转债回售 |
| OPT_STK_ALLOTMENT | 53 | 股票配股 |
| OPT_STK_INCREASE_SHARE | 54 | 股票增发 |
| OPT_COLLATERAL_TRANSFER_IN | 55 | 担保品划入 |
| OPT_COLLATERAL_TRANSFER_OUT | 56 | 担保品划出 |
| OPT_BLOCK_INTENTION_BUY | 57 | 意向申报买入 |
| OPT_BLOCK_INTENTION_SELL | 58 | 意向申报卖出 |
| OPT_BLOCK_PRICE_BUY | 59 | 定价申报买入 |
| OPT_BLOCK_PRICE_SELL | 60 | 定价申报卖出 |
| OPT_BLOCK_CONFIRM_BUY | 61 | 成交申报买入 |
| OPT_BLOCK_CONFIRM_SELL | 62 | 成交申报卖出 |
| OPT_BLOCK_CLOSE_PRICE_BUY | 63 | 盘后定价买入 |
| OPT_BLOCK_CLOSE_PRICE_SELL | 64 | 盘后定价卖出 |
| OPT_GOLD_PRICE_DELIVERY_BUY | 65 | 黄金交割买 |
| OPT_GOLD_PRICE_DELIVERY_SELL | 66 | 黄金交割卖 |
| OPT_GOLD_PRICE_MIDDLE_BUY | 67 | 黄金中立仓买 |
| OPT_GOLD_PRICE_MIDDLE_SELL | 68 | 黄金中立仓卖 |
| OPT_COMPOSE_ONEKEY_BUYSELL | 69 | 组合交易一键买卖 |
| OPT_COMPOSE_GGT_BUY | 70 | 组合交易港股通买入 |
| OPT_COMPOSE_GGT_SELL | 71 | 组合交易港股通卖出 |
| OPT_ODD_SELL | 72 | 零股卖出 |
| OPT_ETF_STOCK_BUY | 73 | 成份股买入 |
| OPT_ETF_STOCK_SELL | 74 | 成份股卖出 |
| OPT_OTC_FUND_SUBSCRIBE | 200 | 场外基金认购 |
| OPT_OTC_FUND_PURCHASE | 201 | 场外基金申购 |
| OPT_OTC_FUND_REDEMPTION | 202 | 场外基金赎回 |
| OPT_OTC_FUND_CONVERT | 203 | 场外基金转换 |
| OPT_OTC_FUND_BONUS_TYPE_UPDATE | 204 | 场外基金分红方式变更 |
| OPT_OTC_CONTRACTUAL_DEPOSIT | 205 | 场外协议存款 |
| OPT_OTC_NON_CONTRACTUAL_DEPOSIT | 206 | 场外非协议存款 |
| OPT_OTC_CONTRACTUAL_DEPOSIT_ASK | 207 | 场外协议存款询价 |
| OPT_OTC_NON_CONTRACTUAL_DEPOSIT_ASK | 208 | 场外非协议存款询价 |
| OPT_OTC_NON_CONTRACTUAL_DEPOSIT_CUR | 209 | 场外非协议活期存款 |
| OPT_OTC_DRAW_DEPOSIT | 210 | 场外存单支取 |
| OPT_OTC_STOCK_INQUIRY | 230 | 网下询价 |
| OPT_OTC_STOCK_PURCHASE | 231 | 网下申购 |
| OPT_OPTION_NS_DEPOSIT | 1001 | 场外转账入金 |
| OPT_OPTION_NS_WITHDRAW | 1002 | 场外转账出金 |
| OPT_OPTION_NS_INOUT | 1003 | 场外互转 |
| OPT_ETF_PURCHASE | 1004 | ETF申购 |
| OPT_ETF_REDEMPTION | 1005 | ETF赎回 |
| OPT_OUTER_BUY | 1006 | 外盘买入 |
| OPT_OUTER_SELL | 1007 | 外盘卖出 |
| OPT_OUTER_CAN_CLOSE_BUY | 1008 | 外盘可平买仓 |
| OPT_OUTER_CAN_CLOSE_SELL | 1009 | 外盘可平卖仓 |
| OPT_SLO_SELL_SPECIAL | 1010 | 专项融券卖出 |
| OPT_BUY_SECU_REPAY_SPECIAL | 1011 | 专项买券还券 |
| OPT_DIRECT_SECU_REPAY_SPECIAL | 1012 | 专项直接还券 |
| OPT_NEEQ_O3B_LIMIT_PRICE_BUY | 1013 | 全国股转-两网及退市交易-限价买入 |
| OPT_NEEQ_O3B_LIMIT_PRICE_SELL | 1014 | 全国股转-两网及退市交易-限价卖出 |
| OPT_IBANK_BOND_BUY | 1015 | 投行债券买入 |
| OPT_IBANK_BOND_SELL | 1016 | 投行债券卖出 |
| OPT_IBANK_FUND_REPURCHASE | 1017 | 质押式融资回购 |
| OPT_IBANK_BOND_REPURCHASE | 1018 | 质押式融券回购 |
| OPT_IBANK_BOND_REPAY | 1019 | 质押式融资购回 |
| OPT_IBANK_FUND_RETRIEVE | 1020 | 质押式融券购回 |
| OPT_INTEREST_FEE | 1021 | 融券息费 |
| OPT_FIN_BUY_SPECIAL | 1022 | 专项融资买入 |
| OPT_SELL_CASH_REPAY_SPECIAL | 1023 | 专项卖券还款 |
| OPT_DIRECT_CASH_REPAY_SPECIAL | 1024 | 专项直接还款 |
| OPT_FUND_PRICE_BUY | 1025 | 货币基金申购 |
| OPT_FUND_PRICE_SELL | 1026 | 货币基金赎回 |
| OPT_N3B_CALL_AUCTION_BUY | 1027 | 协议转让-集合竞价买入 |
| OPT_N3B_CALL_AUCTION_SELL | 1028 | 协议转让-集合竞价卖出 |
| OPT_N3B_AFTER_HOURS_BUY | 1029 | 全国股转-盘后协议买入 |
| OPT_N3B_AFTER_HOURS_SELL | 1030 | 全国股转-盘后协议卖出 |
| OPT_ETF_HEDGE | 1031 | ETF套利 |
| OPT_QUOTATION_REPURCHASE_BUY | 1032 | 报价回购买入 |
| OPT_QUOTATION_REPURCHASE_STOP | 1033 | 报价回购终止续做 |
| OPT_QUOTATION_REPURCHASE_BEFORE | 1034 | 报价回购提前购回 |
| OPT_QUOTATION_REPURCHASE_RESERVATION | 1035 | 报价回购购回预约 |
| OPT_QUOTATION_REPURCHASE_CANCEL | 1036 | 报价回购取消预约 |
| OPT_BLOCK_CONFIRM_MATCH_BUY | 1037 | 成交申报配对买入 |
| OPT_BLOCK_CONFIRM_MATCH_SELL | 1038 | 成交申报配对卖出 |
| OPT_FUTURE_OPTION_ABANDON | 1039 | 期货期权放弃行权 |
| OPT_ONEKEY_TRANSFER | 1040 | 一键划转 |
| OPT_ONEKEY_TRANSFER_IN | 1041 | 一键划入 |
| OPT_ONEKEY_TRANSFER_OUT | 1042 | 一键划出 |
| OPT_AFTER_FIX_BUY | 1043 | 盘后定价买入 |
| OPT_AFTER_FIX_SELL | 1044 | 盘后定价卖 |
| OPT_AGREEMENT_REPURCHASE_TRANSACTION_DEC_FORWARD | 1045 | 成交申报正回购 |
| OPT_AGREEMENT_REPURCHASE_TRANSACTION_DEC_REVERSE | 1046 | 成交申报逆回购 |
| OPT_AGREEMENT_REPURCHASE_EXPIRE_CONFIRM | 1047 | 到期确认 |
| OPT_AGREEMENT_REPURCHASE_ADVANCE_REPURCHASE | 1048 | 提前购回正回购 |
| OPT_AGREEMENT_REPURCHASE_ADVANCE_REVERSE | 1049 | 提前购回逆回购 |
| OPT_AGREEMENT_REPURCHASE_EXPIRE_RENEW | 1050 | 到期续做正回购 |
| OPT_AGREEMENT_REPURCHASE_EXPIRE_REVERSE | 1051 | 到期续做逆回购 |
| OPT_TRANSACTION_IN_CASH_BUY | 1052 | 现券买入 |
| OPT_TRANSACTION_IN_CASH_SELL | 1053 | 现券卖出 |
| OPT_OUTRIGHT_REPO_FUND_REPURCHASE | 1054 | 买断式融资回购 |
| OPT_OUTRIGHT_REPO_BOND_REPURCHASE | 1055 | 买断式融券回购 |
| OPT_OUTRIGHT_REPO_BOND_REPAY | 1056 | 买断式融资购回 |
| OPT_OUTRIGHT_REPO_FUND_RETRIEVE | 1057 | 买断式融券购回 |
| OPT_DISTRIBUTION_BUYING | 1058 | 分销买入 |
| OPT_FIXRATE_TO_FLOATINGRATE | 1059 | 固定利率换浮动利率 |
| OPT_FLOATINGRATE_TO_FIXRATE | 1060 | 浮动利率换固定利率 |
| OPT_IBANK_TRANSFER_OUT | 1061 | 银行间转出托管 |
| OPT_IBANK_TRANSFER_IN | 1062 | 银行间转入托管 |
| OPT_AGREEMENT_REPURCHASE_INTENTION_BUY | 1063 | 意向申报正回购买入 |
| OPT_AGREEMENT_REPURCHASE_INTENTION_SELL | 1064 | 意向申报正回购卖出 |
| OPT_AGREEMENT_REPURCHASE_BIZ_APPLY_CONFIRM | 1065 | 协议回购成交申报确认 |
| OPT_AGREEMENT_REPURCHASE_BIZ_APPLY_REJECT | 1066 | 协议回购成交申报拒绝 |
| OPT_AGREEMENT_REPURCHASE_CONTINUE_CONFIRM | 1067 | 协议回购到期续做申报确认 |
| OPT_AGREEMENT_REPURCHASE_CONTINUE_REJECT | 1068 | 协议回购到期续做申报拒绝 |
| OPT_AGREEMENT_REPURCHASE_INTENTION_CHANGE_BONDS | 1069 | 协议回购换券申报 |
| OPT_AGREEMENT_REPURCHASE_INTENTION_CHANGE_BONDS_CONFIRM | 1070 | 协议回购换券申报确认 |
| OPT_AGREEMENT_REPURCHASE_INTENTION_CHANGE_BONDS_REJECT | 1071 | 协议回购换券申报拒绝 |
| OPT_AGREEMENT_REPURCHASE_STOP_AHEAD_CONFIRM | 1072 | 协议回购正回购提前终止申报确认 |
| OPT_AGREEMENT_REPURCHASE_STOP_AHEAD_REJECT | 1073 | 协议回购正回购提前终止申报拒绝 |
| OPT_AGREEMENT_REPURCHASE_RELEASE_PLEDGE | 1074 | 协议回购正回购方解除质押申报 |
| OPT_AGREEMENT_REPURCHASE_RELEASE_PLEDGE_CONFIRM | 1075 | 协议回购正回购解除质押申报确认 |
| OPT_AGREEMENT_REPURCHASE_RELEASE_PLEDGE_REJECT | 1076 | 协议回购正回购解除质押申报拒绝 |
| OPT_AGREEMENT_REPURCHASE_EXPIRE_CONFIRM_SELL | 1077 | 深圳到期确认卖出 |
| OPT_LOAN_DISTRIBUTION_BUY | 1078 | 债券分销 |
| OPT_PREFERENCE_SHARES_BIDDING_BUY | 1079 | 优先股竞价买入 |
| OPT_PREFERENCE_SHARES_BIDDING_SELL | 1080 | 优先股竞价卖出 |
| OPT_TOC_BOND | 1081 | 债券转托管 |
| OPT_TOC_FUND | 1082 | 基金转托管 |
| OPT_IBANK_BORROW | 1083 | 同业拆入 |
| OPT_IBANK_LOAN | 1084 | 同业拆出 |
| OPT_IBANK_BORROW_REPAY | 1085 | 拆入还款 |
| OPT_IBANK_LOAN_REPAY | 1086 | 拆出还款 |
| OPT_FINANCIAL_PRODUCT_BUY | 1087 | 理财产品申购 |
| OPT_FINANCIAL_PRODUCT_SELL | 1088 | 理财产品赎回 |
| OPT_OPTION_COMB_EXERCISE | 1089 | 组合行权 |
| OPT_OPTION_BUILD_COMB_STRATEGY | 1090 | 构建组合策略 |
| OPT_OPTION_RELEASE_COMB_STRATEGY | 1091 | 解除组合策略 |
| OPT_AGREEMENT_REPURCHASE_REVERSE_STOP_AHEAD_CONFIRM | 1092 | 协议回购逆回购提前终止申报确认 |
| OPT_AGREEMENT_REPURCHASE_REVERSE_STOP_AHEAD_REJECT | 1093 | 协议回购逆回购提前终止申报拒绝 |
| OPT_AGREEMENT_REPURCHASE_REVERSE_RELEASE_PLEDGE | 1094 | 协议回购逆回购方解除质押申报 |
| OPT_AGREEMENT_REPURCHASE_REVERSE_RELEASE_PLEDGE_CONFIRM | 1095 | 协议回购逆回购解除质押申报确认 |
| OPT_AGREEMENT_REPURCHASE_REVERSE_RELEASE_PLEDGE_REJECT | 1096 | 协议回购逆回购解除质押申报拒绝 |
| OPT_BOND_TENDER | 1097 | 债券投标 |
| OPT_FINANCIAL_PRODUCT_CALL | 1098 | 理财产品认购 |
| OPT_NEEQ_O3B_CONTINUOUS_AUCTION_BUY | 1099 | 全国股转-北交所买入 |
| OPT_NEEQ_O3B_CONTINUOUS_AUCTION_SELL | 1100 | 全国股转-北交所卖出 |
| OPT_NEEQ_O3B_ASK_PRICE | 1101 | 全国股转-申购-询价申报 |
| OPT_NEEQ_O3B_PRICE_CONFIRM | 1102 | 全国股转-申购-申购申报 |
| OPT_NEEQ_O3B_BLOCKTRADING_BUY | 1103 | 全国股转-大宗交易买入 |
| OPT_NEEQ_O3B_BLOCKTRADING_SELL | 1104 | 全国股转-大宗交易卖出 |
| OPT_LMT_LOAN_SET | 1105 | 转融通非约定出借申报 |
| OPT_LMT_LOAN_CONVENTION | 1106 | 转融通约定出借申报 |
| OPT_LMT_LOAN_RENEWAL | 1107 | 转融通出借展期 |
| OPT_LMT_LOAN_SETTLE_EARLY | 1108 | 转融通出借提前了结 |
| OPT_CROSS_MARKET_IN_ETF_PURCHASE | 1109 | 跨市场ETF场内申购 |
| OPT_CROSS_MARKET_IN_ETF_REDEMPTION | 1110 | 跨市场ETF场内赎回 |
| OPT_CROSS_MARKET_OUT_ETF_PURCHASE | 1111 | 跨市场ETF场外申购 |
| OPT_CROSS_MARKET_OUT_ETF_REDEMPTION | 1112 | 跨市场ETF场外赎回 |
| OPT_CREDIT_APPOINTMENT | 1113 | 券源预约 |
| OPT_OFF_IPO_PUB_PRICE | 1114 | 网下申购-公开发行询价 |
| OPT_OFF_IPO_PUB_PURCHASE | 1115 | 网下申购-公开发行申购 |
| OPT_OFF_IPO_NON_PUB_PRICE | 1116 | 网下申购-非公开发行询价 |
| OPT_OFF_IPO_NON_PUB_PURCHASE | 1117 | 网下申购-非公开发行申购 |
| OPT_IBANK_PUT | 1118 | 债券回售 |
| OPT_IBANK_BOND_BORROW | 1119 | 债券借贷融入 |
| OPT_IBANK_BOND_LEND | 1120 | 债券借贷融出 |
| OPT_IBANK_BOND_BORROW_REPAY | 1121 | 债券借贷融入购回 |
| OPT_IBANK_BOND_LEND_RETRIEVE | 1122 | 债券借贷融出购回 |
| OPT_IBANK_BOND_DISPLACE | 1123 | 债券借贷-质押券置换 |
| OPT_LENDING_INTEGRATE_INTO | 1124 | 融券通-预约融券融入 |
| OPT_LENDING_MELT_OUT | 1125 | 融券通-预约融券融出 |
| OPT_FICC_MANUAL_DECLARE_BUY | 1126 | 固收业务-点击成交-报价申报买入 |
| OPT_FICC_MANUAL_DECLARE_SELL | 1127 | 固收业务-点击成交-报价申报卖出 |
| OPT_FICC_MANUAL_CONFIRM_BUY_CONFIRM | 1128 | 固收业务-点击成交-报价确认-买入-确认 |
| OPT_FICC_MANUAL_CONFIRM_BUY_REJECT | 1129 | 固收业务-点击成交-报价确认-买入-拒绝 |
| OPT_FICC_MANUAL_CONFIRM_SELL_CONFIRM | 1130 | 固收业务-点击成交-报价确认-卖出-确认 |
| OPT_FICC_MANUAL_CONFIRM_SELL_REJECT | 1131 | 固收业务-点击成交-报价确认-卖出-拒绝 |
| OPT_FICC_CONSULT_DECLARE_BUY | 1132 | 固收业务-协商成交-协商申报买入 |
| OPT_FICC_CONSULT_DECLARE_SELL | 1133 | 固收业务-协商成交-协商申报卖出 |
| OPT_FICC_CONSULT_CONFIRM_BUY_CONFIRM | 1134 | 固收业务-协商成交-协商确认-买入-确认 |
| OPT_FICC_CONSULT_CONFIRM_BUY_REJECT | 1135 | 固收业务-协商成交-协商确认-买入-拒绝 |
| OPT_FICC_CONSULT_CONFIRM_SELL_CONFIRM | 1136 | 固收业务-协商成交-协商确认-卖出-确认 |
| OPT_FICC_CONSULT_CONFIRM_SELL_REJECT | 1137 | 固收业务-协商成交-协商确认-卖出-拒绝 |
| OPT_FICC_ENQUIRY_DECLARE_BUY | 1138 | 固收业务-询价成交-询价申报买入 |
| OPT_FICC_ENQUIRY_DECLARE_SELL | 1139 | 固收业务-询价成交-询价申报卖出 |
| OPT_FICC_ENQUIRY_REPLAY_BUY_CONFIRM | 1140 | 固收业务-询价成交-报价回复-买入-确认 |
| OPT_FICC_ENQUIRY_REPLAY_BUY_REJECT | 1141 | 固收业务-询价成交-报价回复-买入-拒绝--预留字段 |
| OPT_FICC_ENQUIRY_REPLAY_SELL_CONFIRM | 1142 | 固收业务-询价成交-报价回复-卖出-确认 |
| OPT_FICC_ENQUIRY_REPLAY_SELL_REJECT | 1143 | 固收业务-询价成交-报价回复-卖出-拒绝--预留字段 |
| OPT_FICC_ENQUIRY_INQUIRY_BUY_CONFIRM | 1144 | 固收业务-询价成交-询价成交-买入-确认 |
| OPT_FICC_ENQUIRY_INQUIRY_BUY_REJECT | 1145 | 固收业务-询价成交-询价成交-买入-拒绝--预留字段 |
| OPT_FICC_ENQUIRY_INQUIRY_SELL_CONFIRM | 1146 | 固收业务-竞买成交-询价成交-卖出-确认 |
| OPT_FICC_ENQUIRY_INQUIRY_SELL_REJECT | 1147 | 固收业务-竞买成交-询价成交-卖出-拒绝--预留字段 |
| OPT_FICC_BINDDING_RESERVE_BUY | 1148 | 固收业务-竞买成交-竞买预约买入 |
| OPT_FICC_BINDDING_RESERVE_SELL | 1149 | 固收业务-竞买成交-竞买预约卖出 |
| OPT_FICC_BINDDING_DECLARE_BUY | 1150 | 固收业务-竞买成交-竞买申报买入 |
| OPT_FICC_BINDDING_DECLARE_SELL | 1151 | 固收业务-竞买成交-竞买申报卖出 |
| OPT_FICC_BINDDING_PRICE_DECLARE_BUY | 1152 | 固收业务-竞买成交-应价申报买入 |
| OPT_FICC_BINDDING_PRICE_DECLARE_SELL | 1153 | 固收业务-竞买成交-应价申报卖出 |
| OPT_OPTION_BUY_CLOSE_THEN_OPEN | 1154 | 买入优先平仓，个股期权交易业务补充类型 |
| OPT_OPTION_SELL_CLOSE_THEN_OPEN | 1155 | 卖出优先平仓 |
| OPT_FUND_TRANSFER_IN | 1156 | 资金划入 |
| OPT_FUND_TRANSFER_OUT | 1157 | 资金划出 |

###### #enum_EOrderType - 算法交易、普通交易类型

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| OTP_ORDINARY | 0 | 常规 |
| OTP_ALGORITHM | 1 | 算法交易 |
| OTP_RANDVOLUME | 2 | 随机量交易 |
| OTP_ALGORITHM3 | 3 | 算法交易3 |
| OTP_ZXJT | 4 | 中信建投算法 |
| OTP_ZSGS | 5 | 隔时交易 |
| OTP_ORDINARY_BASKET_TRIGGER_SINGLE_ORDER | 6 | 普通交易的触价单笔委托方式 |
| OTP_ALGORITHM_BASKET_TRIGGER_SINGLE_ORDER | 7 | 算法交易的触价单笔委托方式 |
| OTP_ZXZQ | 8 | 中信证券算法 |
| OTP_GENUS | 9 | 金纳算法 |
| OTP_JAZZ | 10 | 爵士算法 |
| OTP_VWAP | 11 | 智能VWAP |
| OTP_TWAP | 12 | 智能TWAP |
| OTP_XTALGO | 13 | 智能算法 |
| OTP_HUACHUANG | 14 | 华创算法 |
| OTP_HUARUN | 15 | 华润算法 |
| OTP_CUSTOM | 16 | 回转算法 |
| OPT_EXTERN | 17 | 主动算法 |
| OTP_GUANGFA | 18 | 广发算法 |

###### #enum_EPriceType - 价格类型

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| PRTP_SALE5 | 0 | 卖5 |
| PRTP_SALE4 | 1 | 卖4 |
| PRTP_SALE3 | 2 | 卖3 |
| PRTP_SALE2 | 3 | 卖2 |
| PRTP_SALE1 | 4 | 卖1 |
| PRTP_LATEST | 5 | 最新价 |
| PRTP_BUY1 | 6 | 买1 |
| PRTP_BUY2 | 7 | 买2 |
| PRTP_BUY3 | 8 | 买3 |
| PRTP_BUY4 | 9 | 买4 |
| PRTP_BUY5 | 10 | 买5 |
| PRTP_FIX | 11 | 指定价 |
| PRTP_MARKET | 12 | 市价_涨跌停价 |
| PRTP_HANG | 13 | 挂单价 |
| PRTP_COMPETE | 14 | 对手价 |
| PRTP_AUTO | 15 | 自动盘口 |
| PRTP_CLOSE | 16 | 昨收价 |
| PRTP_AVERAGE | 17 | 大宗加权平均价 |
| PRTP_MARKET_BEST | 18 | 市价_最优价 |
| PRTP_MARKET_CANCEL | 19 | 市价_即成剩撤 |
| PRTP_MARKET_CANCEL_ALL | 20 | 市价_全额成交或撤 |
| PRTP_MARKET_CANCEL_1 | 21 | 市价_最优1档即成剩撤 |
| PRTP_MARKET_CANCEL_5 | 22 | 市价_最优5档即成剩撤 |
| PRTP_MARKET_CONVERT_1 | 23 | 市价_最优1档即成剩转 |
| PRTP_MARKET_CONVERT_5 | 24 | 市价_最优5档即成剩转 |
| PRTP_STK_OPTION_ASK | 25 | 询价 |
| PRTP_STK_OPTION_FIX_CANCEL_ALL | 26 | 限价即时全部成交否则撤单 |
| PRTP_STK_OPTION_MARKET_CACEL_LEFT | 27 | 市价即时成交剩余撤单 |
| PRTP_STK_OPTION_MARKET_CANCEL_ALL | 28 | 市价即时全部成交否则撤单 |
| PRTP_STK_OPTION_MARKET_CONVERT_FIX | 29 | 市价剩余转限价 |
| PRTP_SALE6 | 30 | 卖6 |
| PRTP_SALE7 | 31 | 卖7 |
| PRTP_SALE8 | 32 | 卖8 |
| PRTP_SALE9 | 33 | 卖9 |
| PRTP_SALE10 | 34 | 卖10 |
| PRTP_BUY6 | 35 | 买6 |
| PRTP_BUY7 | 36 | 买7 |
| PRTP_BUY8 | 37 | 买8 |
| PRTP_BUY9 | 38 | 买9 |
| PRTP_BUY10 | 39 | 买10 |
| PRTP_UPPER_LIMIT_PRICE | 40 | 涨停价 |
| PRTP_LOWER_LIMIT_PRICE | 41 | 跌停价 |
| PRTP_MARKET_SH_CONVERT_5_CANCEL | 42 | 最优五档即时成交剩余撤销 |
| PRTP_MARKET_SH_CONVERT_5_LIMIT | 43 | 最优五档即时成交剩转限价 |
| PRTP_MARKET_PEER_PRICE_FIRST | 44 | 对手方最优价格委托 |
| PRTP_MARKET_MINE_PRICE_FIRST | 45 | 本方最优价格委托 |
| PRTP_MARKET_SZ_INSTBUSI_RESTCANCEL | 46 | 即时成交剩余撤销委托 |
| PRTP_MARKET_SZ_CONVERT_5_CANCEL | 47 | 最优五档即时成交剩余撤销委托 |
| PRTP_MARKET_SZ_FULL_REAL_CANCEL | 48 | 全额成交或撤销委托 |
| PRTP_AFTER_FIX_PRICE | 49 | 盘后定价申报 |

###### #enum_ETaskStatus - 任务状态

| 变量名称 | 数值 | 描述 |
| --- | --- | --- |
| TASK_STATUS_UNKNOWN | 0 | 未知 |
| TASK_STATUS_WAITING | 1 | 等待 |
| TASK_STATUS_COMMITING | 2 | 提交中 |
| TASK_STATUS_RUNNING | 3 | 执行中 |
| TASK_STATUS_PAUSE | 4 | 暂停 |
| TASK_STATUS_CANCELING_DEPRECATED | 5 | 撤销中（已弃用） |
| TASK_STATUS_EXCEPTION_CANCELING_DEPRECATED | 6 | 异常撤销中（已弃用） |
| TASK_STATUS_COMPLETED | 7 | 完成 |
| TASK_STATUS_CANCELED | 8 | 已撤 |
| TASK_STATUS_REJECTED | 9 | 打回 |
| TASK_STATUS_EXCEPTION_CANCELED | 10 | 异常终止 |
| TASK_STATUS_DROPPED | 11 | 放弃（用于组合交易中，放弃补单） |
| TASK_STATUS_FORCE_CANCELED_DEPRECATED | 12 | 强制终止（已弃用） |



---

### #实时主推函数

**来源**: [https://dict.thinktrader.net/innerApi/callback_function.html](https://dict.thinktrader.net/innerApi/callback_function.html)



##### #实时主推函数

###### #account_callback - 资金账号状态变化主推

提示

用法：account_callback(ContextInfo, accountInfo)

释义：当资金账号状态有变化时，这个函数被客户端调用

参数：

返回：无

示例：

```python
#coding:gbk
def show_data(data):
    tdata = {}
    for ar in dir(data):
        if ar[:2] != 'm_':continue
        try:
            tdata[ar] = data.__getattribute__(ar)
        except:
            tdata[ar] = '<CanNotConvert>'
    return tdata

def init(ContextInfo):
    # 设置对应的资金账号
    # 示例需要在策略交易界面运行
    ContextInfo.set_account(account)
    
def after_init(ContextInfo):
    # 在策略交易界面运行时，account的值会被赋值为策略配置中的账号，编辑器界面运行时，需要手动赋值
    # 编译器界面里执行的下单函数不会产生实际委托  
    passorder(23, 1101, account, "000001.SZ", 5, 0, 100, "示例", 2, "投资备注",ContextInfo)
    pass

def account_callback(ContextInfo, accountInfo):
    print(show_data(accountInfo)) 


```

```python
{'m_Enable': True, 'm_dAssetBalance': 9975010.001775814, 'm_dAssureAsset': 9975010.001775814, 'm_dAvailable': 9555238.805375814, 'm_dBalance': 9975010.001775814, 'm_dBuyWaitMoney': 0.0, 'm_dCashIn': 0.0, 'm_dCloseProfit': 0.0, 'm_dCommission': 14.284000000000006, 'm_dCredit': 0.0, 'm_dCurrMargin': 0.0, 'm_dDeposit': 0.0, 'm_dEntrustAsset': 0.0, 'm_dFetchBalance': 9556221.001775814, 'm_dFrozenCash': 982.1964, 'm_dFrozenCommission': 0.0, 'm_dFrozenMargin': 9555238.805375814, 'm_dFrozenRoyalty': 0.0, 'm_dFundValue': 0.0, 'm_dGoldFrozen': 0.0, 'm_dGoldValue': 0.0, 'm_dInitBalance': 0.0, 'm_dInitCloseMoney': -4249.283999999998, 'm_dInstrumentValue': 418789.0, 'm_dInstrumentValueRMB': 0.0, 'm_dIntradayBalance': 0.0, 'm_dIntradayFreedBalance': 0.0, 'm_dLoanValue': 0.0, 'm_dLongValue': 0.0, 'm_dMargin': 0.0, 'm_dMaxMarginRate': 0.0, 'm_dMortgage': 0.0, 'm_dNav': 0.0, 'm_dNetValue': 0.0, 'm_dOccupiedBalance': 0.0, 'm_dPositionProfit': -3441.6657800000025, 'm_dPreBalance': 9556221.001775814, 'm_dPreCredit': 0.0, 'm_dPreMortgage': 0.0, 'm_dPurchasingPower': 0.0, 'm_dRawMargin': 0.0, 'm_dRealRiskDegree': 0.0, 'm_dRealUsedMargin': 0.0, 'm_dReceiveInterestTotal': 0.0, 'm_dRepurchaseValue': 0.0, 'm_dRisk': 0.0, 'm_dRoyalty': 0.0, 'm_dSellWaitMoney': 0.0, 'm_dShortValue': 0.0, 'm_dStockValue': 418789.0, 'm_dSubscribeFee': 0.0, 'm_dTotalDebit': 0.0, 'm_dWithdraw': 0.0, 'm_nBrokerType': 2, 'm_nDirection': 48, 'm_strAccountID': '2000567', 'm_strAccountKey': '2____11194____114911____49____2000567____', 'm_strAccountRemark': '', 'm_strBrokerName': '', 'm_strMoneyType': '', 'm_strOpenDate': '', 'm_strStatus': '准备登录', 'm_strTradingDate': '20240220'}
{'m_Enable': True, 'm_dAssetBalance': 9975010.001775814, 'm_dAssureAsset': 9975010.001775814, 'm_dAvailable': 9556221.001775814, 'm_dBalance': 9975010.001775814, 'm_dBuyWaitMoney': 0.0, 'm_dCashIn': 0.0, 'm_dCloseProfit': 0.0, 'm_dCommission': 14.284000000000006, 'm_dCredit': 0.0, 'm_dCurrMargin': 0.0, 'm_dDeposit': 0.0, 'm_dEntrustAsset': 0.0, 'm_dFetchBalance': 9556221.001775814, 'm_dFrozenCash': 0.0, 'm_dFrozenCommission': 0.0, 'm_dFrozenMargin': 9556221.001775814, 'm_dFrozenRoyalty': 0.0, 'm_dFundValue': 0.0, 'm_dGoldFrozen': 0.0, 'm_dGoldValue': 0.0, 'm_dInitBalance': 0.0, 'm_dInitCloseMoney': -4249.283999999998, 'm_dInstrumentValue': 418789.0, 'm_dInstrumentValueRMB': 0.0, 'm_dIntradayBalance': 0.0, 'm_dIntradayFreedBalance': 0.0, 'm_dLoanValue': 0.0, 'm_dLongValue': 0.0, 'm_dMargin': 0.0, 'm_dMaxMarginRate': 0.0, 'm_dMortgage': 0.0, 'm_dNav': 0.0, 'm_dNetValue': 0.0, 'm_dOccupiedBalance': 0.0, 'm_dPositionProfit': -3441.6657800000025, 'm_dPreBalance': 9556221.001775814, 'm_dPreCredit': 0.0, 'm_dPreMortgage': 0.0, 'm_dPurchasingPower': 0.0, 'm_dRawMargin': 0.0, 'm_dRealRiskDegree': 0.0, 'm_dRealUsedMargin': 0.0, 'm_dReceiveInterestTotal': 0.0, 'm_dRepurchaseValue': 0.0, 'm_dRisk': 0.0, 'm_dRoyalty': 0.0, 'm_dSellWaitMoney': 0.0, 'm_dShortValue': 0.0, 'm_dStockValue': 418789.0, 'm_dSubscribeFee': 0.0, 'm_dTotalDebit': 0.0, 'm_dWithdraw': 0.0, 'm_nBrokerType': 2, 'm_nDirection': 48, 'm_strAccountID': '2000567', 'm_strAccountKey': '2____11194____114911____49____2000567____', 'm_strAccountRemark': '', 'm_strBrokerName': '', 'm_strMoneyType': '', 'm_strOpenDate': '', 'm_strStatus': '准备登录', 'm_strTradingDate': '20240220'}
{'m_Enable': True, 'm_dAssetBalance': 9975010.001775814, 'm_dAssureAsset': 9975010.001775814, 'm_dAvailable': 9555238.805375814, 'm_dBalance': 9975010.001775814, 'm_dBuyWaitMoney': 0.0, 'm_dCashIn': 0.0, 'm_dCloseProfit': 0.0, 'm_dCommission': 14.480400000000007, 'm_dCredit': 0.0, 'm_dCurrMargin': 0.0, 'm_dDeposit': 0.0, 'm_dEntrustAsset': 0.0, 'm_dFetchBalance': 9556221.001775814, 'm_dFrozenCash': 0.0, 'm_dFrozenCommission': 0.0, 'm_dFrozenMargin': 9555238.805375814, 'm_dFrozenRoyalty': 0.0, 'm_dFundValue': 0.0, 'm_dGoldFrozen': 0.0, 'm_dGoldValue': 0.0, 'm_dInitBalance': 0.0, 'm_dInitCloseMoney': -4249.283999999998, 'm_dInstrumentValue': 419771.0, 'm_dInstrumentValueRMB': 0.0, 'm_dIntradayBalance': 0.0, 'm_dIntradayFreedBalance': 0.0, 'm_dLoanValue': 0.0, 'm_dLongValue': 0.0, 'm_dMargin': 0.0, 'm_dMaxMarginRate': 0.0, 'm_dMortgage': 0.0, 'm_dNav': 0.0, 'm_dNetValue': 0.0, 'm_dOccupiedBalance': 0.0, 'm_dPositionProfit': -3441.6657800000025, 'm_dPreBalance': 9556221.001775814, 'm_dPreCredit': 0.0, 'm_dPreMortgage': 0.0, 'm_dPurchasingPower': 0.0, 'm_dRawMargin': 0.0, 'm_dRealRiskDegree': 0.0, 'm_dRealUsedMargin': 0.0, 'm_dReceiveInterestTotal': 0.0, 'm_dRepurchaseValue': 0.0, 'm_dRisk': 0.0, 'm_dRoyalty': 0.0, 'm_dSellWaitMoney': 0.0, 'm_dShortValue': 0.0, 'm_dStockValue': 419771.0, 'm_dSubscribeFee': 0.0, 'm_dTotalDebit': 0.0, 'm_dWithdraw': 0.0, 'm_nBrokerType': 2, 'm_nDirection': 48, 'm_strAccountID': '2000567', 'm_strAccountKey': '2____11194____114911____49____2000567____', 'm_strAccountRemark': '', 'm_strBrokerName': '', 'm_strMoneyType': '', 'm_strOpenDate': '', 'm_strStatus': '准备登录', 'm_strTradingDate': '20240220'}

```

###### #task_callback - 账号任务状态变化主推

提示

用法：task_callback(ContextInfo, taskInfo)

释义：当账号任务状态有变化时，这个函数被客户端调用

参数：

返回：无

示例：

```python
#coding:gbk
def show_data(data):
    tdata = {}
    for ar in dir(data):
        if ar[:2] != 'm_':continue
        try:
            tdata[ar] = data.__getattribute__(ar)
        except:
            tdata[ar] = '<CanNotConvert>'
    return tdata

def init(ContextInfo):
    # 设置对应的资金账号
    # 示例需要在策略交易界面运行
    ContextInfo.set_account(account)
    
def after_init(ContextInfo):
    # 在策略交易界面运行时，account的值会被赋值为策略配置中的账号，编辑器界面运行时，需要手动赋值
    # 编译器界面里执行的下单函数不会产生实际委托  
    passorder(23, 1101, account, "000001.SZ", 5, 0, 100, "示例", 2, "投资备注",ContextInfo)
    pass

def task_callback(ContextInfo, taskInfo):
    print(show_data(taskInfo))

```

```python
{'m_3rdPartyTradeParam': '', 'm_cancelTime': 2147483647, 'm_dFixPrice': 9.82, 'm_eOperationType': 18, 'm_eOrderType': 0, 'm_ePriceType': 5, 'm_eStatus': 3, 'm_endTime': 2147483647, 'm_nBusinessNum': 0, 'm_nGroupId': 11, 'm_nNum': 100, 'm_nTaskId': '11', 'm_script': '', 'm_startTime': 1708420476, 'm_stockCode': '000001.SZ', 'm_strAccountID': '2000567', 'm_strMsg': '9.8200全部委托! 报价行情已8076秒未更新!', 'm_strRemark': '投资备注'}
{'m_3rdPartyTradeParam': '', 'm_cancelTime': 2147483647, 'm_dFixPrice': 9.82, 'm_eOperationType': 18, 'm_eOrderType': 0, 'm_ePriceType': 5, 'm_eStatus': 3, 'm_endTime': 2147483647, 'm_nBusinessNum': 100, 'm_nGroupId': 11, 'm_nNum': 100, 'm_nTaskId': '11', 'm_script': '', 'm_startTime': 1708420476, 'm_stockCode': '000001.SZ', 'm_strAccountID': '2000567', 'm_strMsg': '9.8200全部委托! 报价行情已8076秒未更新!', 'm_strRemark': '投资备注'}
{'m_3rdPartyTradeParam': '', 'm_cancelTime': 2147483647, 'm_dFixPrice': 9.82, 'm_eOperationType': 18, 'm_eOrderType': 0, 'm_ePriceType': 5, 'm_eStatus': 7, 'm_endTime': 1708420476, 'm_nBusinessNum': 100, 'm_nGroupId': 11, 'm_nNum': 100, 'm_nTaskId': '11', 'm_script': '', 'm_startTime': 1708420476, 'm_stockCode': '000001.SZ', 'm_strAccountID': '2000567', 'm_strMsg': '任务完成', 'm_strRemark': '投资备注'}
{'m_3rdPartyTradeParam': '', 'm_cancelTime': 2147483647, 'm_dFixPrice': 9.82, 'm_eOperationType': 18, 'm_eOrderType': 0, 'm_ePriceType': 5, 'm_eStatus': 7, 'm_endTime': 1708420476, 'm_nBusinessNum': 100, 'm_nGroupId': 11, 'm_nNum': 100, 'm_nTaskId': '11', 'm_script': '', 'm_startTime': 1708420476, 'm_stockCode': '000001.SZ', 'm_strAccountID': '2000567', 'm_strMsg': '任务完成', 'm_strRemark': '投资备注'}


```

###### #order_callback - 账号委托状态变化主推

提示

用法：order_callback(ContextInfo, orderInfo)

释义：当账号委托状态有变化时，这个函数被客户端调用

参数：

返回：无

示例：

```python
#coding:gbk
def show_data(data):
    tdata = {}
    for ar in dir(data):
        if ar[:2] != 'm_':continue
        try:
            tdata[ar] = data.__getattribute__(ar)
        except:
            tdata[ar] = '<CanNotConvert>'
    return tdata

def init(ContextInfo):
    # 设置对应的资金账号
    # 示例需要在策略交易界面运行
    ContextInfo.set_account(account)
    
def after_init(ContextInfo):
    # 在策略交易界面运行时，account的值会被赋值为策略配置中的账号，编辑器界面运行时，需要手动赋值
    # 编译器界面里执行的下单函数不会产生实际委托  
    passorder(23, 1101, account, "000001.SZ", 5, 0, 100, "示例", 2, "投资备注",ContextInfo)
    pass

def order_callback(ContextInfo, orderInfo):
    print(show_data(orderInfo))

```

```python
{'m_bEnable': True, 'm_dCancelAmount': 0.0, 'm_dFrozenCommission': 0.21600000000000003, 'm_dFrozenMargin': 1080.0, 'm_dLimitPrice': 10.8, 'm_dOrderPriceRMB': 0.0, 'm_dReferenceRate': 0.0, 'm_dShortOccupedMargin': 1.7976931348623157e+308, 'm_dTradeAmount': 0.0, 'm_dTradeAmountRMB': 0.0, 'm_dTradedPrice': 0.0, 'm_eCashgroupProp': 48, 'm_eCoveredFlag': 0, 'm_eEntrustType': 48, 'm_nDirection': 48, 'm_nErrorID': 2147483647, 'm_nFrontID': -1, 'm_nGroupId': 2147483647, 'm_nHedgeFlag': 49, 'm_nOffsetFlag': 48, 'm_nOpType': 23, 'm_nOrderPriceType': 50, 'm_nOrderStatus': 50, 'm_nOrderStrategyType': -946575058, 'm_nOrderSubmitStatus': 51, 'm_nRef': 1745879041, 'm_nSessionID': -1, 'm_nStrategyID': 0, 'm_nTaskId': 1, 'm_nVolumeTotal': 100, 'm_nVolumeTotalOriginal': 100, 'm_nVolumeTraded': 0, 'm_strAccountID': '2000567', 'm_strAccountKey': '2____11194____114911____49____2000567____', 'm_strAccountName': '', 'm_strAccountRemark': '', 'm_strBrokerName': '', 'm_strCancelInfo': '', 'm_strCompactNo': '', 'm_strErrorMsg': '', 'm_strExchangeID': 'SZ', 'm_strExchangeName': '深交所', 'm_strInsertDate': '20240222', 'm_strInsertTime': '091259', 'm_strInstrumentID': '000001', 'm_strInstrumentName': '平安银行', 'm_strLocalInfo': '', 'm_strOptName': '限价买入', 'm_strOption': '', 'm_strOrderParam': '', 'm_strOrderRef': '8875341038780543374', 'm_strOrderStrategyType': '函数下单', 'm_strOrderSysID': '87', 'm_strProductID': '', 'm_strProductName': '', 'm_strRemark': '投资备注', 'm_strSource': '新建策略文件15', 'm_strUnderCode': '', 'm_strXTTrade': '本终端', 'm_xtTag': '<CanNotConvert>'}

```

###### #deal_callback - 账号成交状态变化主推

提示

用法：deal_callback(ContextInfo, dealInfo)

释义：当账号成交状态有变化时，这个函数被客户端调用

参数：

返回：无

示例：

```python
#coding:gbk
def show_data(data):
    tdata = {}
    for ar in dir(data):
        if ar[:2] != 'm_':continue
        try:
            tdata[ar] = data.__getattribute__(ar)
        except:
            tdata[ar] = '<CanNotConvert>'
    return tdata

def init(ContextInfo):
    # 设置对应的资金账号
    # 示例需要在策略交易界面运行
    ContextInfo.set_account(account)
    
def after_init(ContextInfo):
    # 在策略交易界面运行时，account的值会被赋值为策略配置中的账号，编辑器界面运行时，需要手动赋值
    # 编译器界面里执行的下单函数不会产生实际委托  
    passorder(23, 1101, account, "000001.SZ", 5, 0, 100, "示例", 2, "投资备注",ContextInfo)
    pass

def deal_callback(ContextInfo, dealInfo):
    print(show_data(dealInfo))

```

```python
{'m_dCloseProfit': 0.0, 'm_dComssion': 0.19640000000000002, 'm_dOrderPriceRMB': 0.0, 'm_dPrice': 9.82, 'm_dPriceRMB': 0.0, 'm_dReferenceRate': 0.0, 'm_dTradeAmount': 982.0, 'm_dTradeAmountRMB': 0.0, 'm_eCoveredFlag': 48, 'm_eEntrustType': 48, 'm_eFutureTradeType': 48, 'm_nCloseTodayVolume': 0, 'm_nDirection': 48, 'm_nGroupId': 2147483647, 'm_nHedgeFlag': 49, 'm_nOffsetFlag': 48, 'm_nOrderPriceType': 50, 'm_nOrderStrategyType': 0, 'm_nRealOffsetFlag': -1, 'm_nRef': 1209008141, 'm_nStrategyID': 0, 'm_nTaskId': 14, 'm_nVolume': 100, 'm_strAccountID': '2000567', 'm_strAccountKey': '2____11194____114911____49____2000567____', 'm_strAccountRemark': '', 'm_strCompactNo': '', 'm_strExchangeID': 'SZ', 'm_strExchangeName': '深交所', 'm_strInstrumentID': '000001', 'm_strInstrumentName': '平安银行', 'm_strLocalInfo': '', 'm_strOperation': '', 'm_strOptName': '限价买入', 'm_strOrderRef': '8875341038780443523', 'm_strOrderStrategyType': '函数下单', 'm_strOrderSysID': '24500', 'm_strProductID': '', 'm_strProductName': '', 'm_strRemark': '投资备注', 'm_strSource': '新建策略文件15', 'm_strTradeDate': '20240220', 'm_strTradeID': '13', 'm_strTradeTime': '172341', 'm_strXTTrade': '本终端', 'm_xtTag': '<CanNotConvert>'}

```

###### #position_callback - 账号持仓状态变化主推

提示

用法：position_callback(ContextInfo, positonInfo)

释义：当账号持仓状态有变化时，这个函数被客户端调用

参数：

返回：无

示例：

```python
#coding:gbk
def show_data(data):
    tdata = {}
    for ar in dir(data):
        if ar[:2] != 'm_':continue
        try:
            tdata[ar] = data.__getattribute__(ar)
        except:
            tdata[ar] = '<CanNotConvert>'
    return tdata

def init(ContextInfo):
    # 设置对应的资金账号
    # 示例需要在策略交易界面运行
    ContextInfo.set_account(account)
    
def after_init(ContextInfo):
    # 在策略交易界面运行时，account的值会被赋值为策略配置中的账号，编辑器界面运行时，需要手动赋值
    # 编译器界面里执行的下单函数不会产生实际委托  
    passorder(23, 1101, account, "000001.SZ", 5, 0, 100, "示例", 2, "投资备注",ContextInfo)
    pass

def position_callback(ContextInfo, positionInfo):
    print(show_data(positionInfo))


```

```python
{'m_bIsToday': True, 'm_dAvgOpenPrice': 9.417861115, 'm_dCloseAmount': 0.0, 'm_dCloseProfit': 0.0, 'm_dFloatProfit': 11.999999999999744, 'm_dInstrumentValue': 19640.0, 'm_dLastPrice': 9.82, 'm_dLastSettlementPrice': 0.0, 'm_dMargin': 0.0, 'm_dMarketValue': 19640.0, 'm_dOpenCost': 18835.72223, 'm_dOpenPrice': 9.417861115, 'm_dPositionCost': 18835.72223, 'm_dPositionProfit': 804.2777700000006, 'm_dProfitRate': 0.04269959814543308, 'm_dRealUsedMargin': 0.0, 'm_dRedemptionVolume': 0, 'm_dReferenceRate': 0.0, 'm_dRoyalty': 0.0, 'm_dSettlementPrice': 9.82, 'm_dSingleCost': 2.946, 'm_dStaticHoldMargin': 1.7976931348623157e+308, 'm_dStockLastPrice': 1.7976931348623157e+308, 'm_dStructFundVol': 0, 'm_dTotalCost': 5892.0, 'm_eFutureTradeType': 48, 'm_eSideFlag': 48, 'm_nCanUseVolume': 1200, 'm_nCidIncrease': 1953394499, 'm_nCidIsDelist': 678126433, 'm_nCidRateOfCurrentLine': 1667199589, 'm_nCidRateOfTotalValue': 1651272801, 'm_nCloseVolume': 0, 'm_nCoveredVolume': 0, 'm_nDirection': 48, 'm_nEnableExerciseVolume': -1, 'm_nFrozenVolume': 0, 'm_nHedgeFlag': 49, 'm_nLegId': 0, 'm_nOnRoadVolume': 800, 'm_nOptCombUsedVolume': 0, 'm_nPREnableVolume': 2000, 'm_nSettledAmt': 0, 'm_nStrategyID': 0, 'm_nVolume': 2000, 'm_nYesterdayVolume': 1200, 'm_strAccountID': '2000567', 'm_strAccountKey': '2____11194____114911____49____2000567____', 'm_strComTradeID': '', 'm_strExchangeID': 'SZ', 'm_strExchangeName': '深交所', 'm_strExpireDate': '', 'm_strInstrumentID': '000001', 'm_strInstrumentName': '平安银行', 'm_strOpenDate': '', 'm_strProductID': '', 'm_strProductName': '', 'm_strStockHolder': '', 'm_strTradeID': '', 'm_strTradingDay': '20240220', 'm_xtTag': None}

```

###### #orderError_callback - 账号异常下单主推

提示

用法：orderError_callback(ContextInfo,orderArgs,errMsg)

释义：当账号下单异常时，这个函数被客户端调用

参数：

返回：无

示例：

```python
#coding:gbk
def show_data(data):
    tdata = {}
    for ar in dir(data):
        if ar[:2] != 'm_':continue
        try:
            tdata[ar] = data.__getattribute__(ar)
        except:
            tdata[ar] = '<CanNotConvert>'
    return tdata

def init(ContextInfo):
    # 设置对应的资金账号
    # 示例需要在策略交易界面运行
    ContextInfo.set_account(account)
    
def after_init(ContextInfo):
    # 在策略交易界面运行时，account的值会被赋值为策略配置中的账号，编辑器界面运行时，需要手动赋值
    # 编译器界面里执行的下单函数不会产生实际委托  
    passorder(23, 1101, account, "000001.SZ", 11, 0, 100, "示例", 2, "投资备注",ContextInfo)
    pass

def orderError_callback(ContextInfo,orderArgs,errMsg):
    print(show_data(orderArgs))
    print(errMsg)


```

```python
{'accountID': '2000567', 'currentTime': 0, 'formulaName': '', 'modelPrice': 0.0, 'modelVolume': 100.0, 'opType': 23, 'orderCode': 'SZ000001', 'orderType': 1101, 'prType': 11, 'strategyName': '示例_&&&_投资备注'}
[函数交易]　函数: passorder,　证券 [SZ000001] 指定价 无效, 无法下单!

```

##### #其他主推函数

###### #credit_account_callback - 查询信用账户明细回调

用法：credit_account_callback(ContextInfo,seq,result)

释义：查询信用账户明细回调

参数：

###### #credit_opvolume_callback - 查询两融最大可下单量的回调

用法：credit_opvolume_callback(ContextInfo,accid,seq,ret,result)

释义：查询两融最大可下单量的回调。

参数：

示例见query_credit_opvolume



---

### #数据类

**来源**: [https://dict.thinktrader.net/innerApi/data_structure.html](https://dict.thinktrader.net/innerApi/data_structure.html)



##### #数据类

###### #Tick - Tick 对象

行情快照数据

#### #get_market_data_ex/get_full_tick返回对象：

| 字段名 | 数据类型 | 含义 |
| --- | --- | --- |
| time | int | 时间戳 |
| stime | string | 时间戳字符串形式 |
| lastPrice | float | 最新价 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| lastClose | float | 前收盘价 |
| amount | float | 成交总额 |
| volume | int | 成交总量（手） |
| pvolume | int | 原始成交总量(未经过股手转换的成交总量)【不推荐使用】 |
| stockStatus | int | 证券状态 |
| openInt | int | 若是股票，则openInt含义为股票状态，非股票则是持仓量openInt字段说明在新窗口打开 |
| transactionNum | float | 成交笔数(期货没有，单独计算) |
| lastSettlementPrice | float | 前结算(股票为0) |
| settlementPrice | float | 今结算(股票为0) |
| askPrice | list[float] | 多档委卖价 |
| askVol | list[int] | 多档委卖量 |
| bidPrice | list[float] | 多档委买价 |
| bidVol | list[int] | 多档委买量 |

#### #get_market_data返回对象：

| 字段 | 数据类型 | 含义 |
| --- | --- | --- |
| timetag | string | 时间戳，格式为: %Y%m%d %H:%M:%S |
| lastPrice | float | 最新价 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| lastClose | float | 前收盘价 |
| amount | float | 成交额 |
| volume | float | 成交量（手） |
| pvolume | float | 原始成交量（股）【不推荐使用】 |
| stockStatus | int | 作废 参考openInt |
| openInt | float | 若是股票，则openInt含义为股票状态，非股票则是持仓量openInt字段说明 |
| lastSettlementPrice | float | 昨结算价 |
| pe | float | 对于股票是市盈率,对于ETF是iopv值 |
| askPrice | list | 委卖价 |
| bidPrice | list | 委买价 |
| askVol | list | 委卖量 |
| bidVol | list | 委买量 |
| settlementPrice | float | 今结算价 |

#### #subscribe_quote/subscribe_whole_quote回调对象：

同get_full_tick返回结构

###### #Bar - Bar对象

bar数据是指各种频率的行情数据

| 字段 | 数据类型 | 含义 |
| --- | --- | --- |
| time | int | 时间 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| close | float | 收盘价 |
| volume | float | 成交量 |
| amount | float | 成交额 |
| settelementPrice | float | 今结算 |
| openInterest | float | 持仓量 |
| preClose | float | 前收盘价 |
| suspendFlag | int | 停牌1停牌，0 不停牌 |

###### #l2quote - Level2行情快照

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| time | int | 时间戳 |
| stime | string | 时间戳字符串形式 |
| lastPrice | float | 最新价 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| amount | float | 成交额 |
| volume | int | 成交总量 |
| pvolume | int | 原始成交总量(未经过股手转换的成交总量) |
| stockStatus | int | 证券状态 |
| openInt | int | 持仓量 |
| transactionNum | int | 成交笔数(期货没有，单独计算) |
| lastClose | float | 前收盘价 |
| lastSettlementPrice | float | 前结算(股票为0) |
| settlementPrice | float | 今结算(股票为0) |
| askPrice | list[float] | 多档委卖价 |
| askVol | list[int] | 多档委卖量 |
| bidPrice | list[float] | 多档委买价 |
| bidVol | list[int] | 多档委买量 |

###### #l2quoteaux - Level2行情快照补充

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| time | int | 时间戳 |
| stime | string | 时间戳字符串形式 |
| avgBidPrice | float | 委买均价 |
| totalBidQuantity | int | 委买总量 |
| avgOffPrice | float | 委卖均价 |
| totalOffQuantity | int | 委卖总量 |
| withdrawBidQuantity | int | 买入撤单总量 |
| withdrawBidAmount | float | 买入撤单总额 |
| withdrawOffQuantity | int | 卖出撤单总量 |
| withdrawOffAmount | float | 卖出撤单总额 |

###### #l2order - Level2逐笔委托

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| time | int | 时间戳 |
| stime | float | 时间戳浮点数形式 |
| price | float | 委托价 |
| volume | int | 委托量 |
| entrustNo | int | 委托号 |
| entrustType | int | 委托类型 |
| entrustDirection | int | 委托方向 |

提示

注：上交所的撤单信息在逐笔委托的委托方向，区分撤买撤卖

###### #l2transaction - Level2逐笔成交

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| time | int | 时间戳 |
| stime | string | 时间戳字符串形式 |
| price | float | 成交价 |
| volume | int | 成交量 |
| amount | float | 成交额 |
| tradeIndex | int | 成交记录号 |
| buyNo | int | 买方委托号 |
| sellNo | int | 卖方委托号 |
| tradeType | int | 成交类型 |
| tradeFlag | int | 成交标志 |

提示

深交所逐笔成交的撤单标志，没有方向

###### #l2transactioncount - Level2逐笔成交统计

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| time | int | 时间戳 |
| bidNumber | int | 主买单总单数 |
| offNumber | int | 主卖单总单数 |
| ddx | float | 大单动向 |
| ddy | float | 涨跌动因 |
| ddz | float | 大单差分 |
| netOrder | int | 净挂单量 |
| netWithdraw | int | 净撤单量 |
| withdrawBid | int | 总撤买量 |
| withdrawOff | int | 总撤卖量 |
| bidNumberDx | int | 主买单总单数增量 |
| offNumberDx | int | 主卖单总单数增量 |
| transactionNumber | int | 成交笔数增量 |
| bidMostAmount | float | 主买特大单成交额 |
| bidBigAmount | float | 主买大单成交额 |
| bidMediumAmount | float | 主买中单成交额 |
| bidSmallAmount | float | 主买小单成交额 |
| bidTotalAmount | float | 主买累计成交额 |
| offMostAmount | float | 主卖特大单成交额 |
| offBigAmount | float | 主卖大单成交额 |
| offMediumAmount | float | 主卖中单成交额 |
| offSmallAmount | float | 主卖小单成交额 |
| offTotalAmount | float | 主卖累计成交额 |
| unactiveBidMostAmount | float | 被动买特大单成交额 |
| unactiveBidBigAmount | float | 被动买大单成交额 |
| unactiveBidMediumAmount | float | 被动买中单成交额 |
| unactiveBidSmallAmount | float | 被动买小单成交额 |
| unactiveBidTotalAmount | float | 被动买累计成交额 |
| unactiveOffMostAmount | float | 被动卖特大单成交额 |
| unactiveOffBigAmount | float | 被动卖大单成交额 |
| unactiveOffMediumAmount | float | 被动卖中单成交额 |
| unactiveOffSmallAmount | float | 被动卖小单成交额 |
| unactiveOffTotalAmount | float | 被动卖累计成交额 |
| netInflowMostAmount | float | 净流入超大单成交额（lv1数据不支持计算，返回为 0，如有需求可咨询高频资金流数据） |
| netInflowBigAmount | float | 净流入大单成交额（lv1数据不支持计算，返回为 0，如有需求可咨询高频资金流数据） |
| netInflowMediumAmount | float | 净流入中单成交额（lv1数据不支持计算，返回为 0，如有需求可咨询高频资金流数据） |
| netInflowSmallAmount | float | 净流入小单成交额（lv1数据不支持计算，返回为 0，如有需求可咨询高频资金流数据） |
| bidMostVolume | int | 主买特大单成交量 |
| bidBigVolume | int | 主买大单成交量 |
| bidMediumVolume | int | 主买中单成交量 |
| bidSmallVolume | int | 主买小单成交量 |
| bidTotalVolume | int | 主买累计成交量 |
| offMostVolume | int | 主卖特大单成交量 |
| offBigVolume | int | 主卖大单成交量 |
| offMediumVolume | int | 主卖中单成交量 |
| offSmallVolume | int | 主卖小单成交量 |
| offTotalVolume | int | 主卖累计成交量 |
| unactiveBidMostVolume | int | 被动买特大单成交量 |
| unactiveBidBigVolume | int | 被动买大单成交量 |
| unactiveBidMediumVolume | int | 被动买中单成交量 |
| unactiveBidSmallVolume | int | 被动买小单成交量 |
| unactiveBidTotalVolume | int | 被动买累计成交量 |
| unactiveOffMostVolume | int | 被动卖特大单成交量 |
| unactiveOffBigVolume | int | 被动卖大单成交量 |
| unactiveOffMediumVolume | int | 被动卖中单成交量 |
| unactiveOffSmallVolume | int | 被动卖小单成交量 |
| unactiveOffTotalVolume | int | 被动卖累计成交量 |
| netInflowMostVolume | int | 净流入超大单成交量 |
| netInflowBigVolume | int | 净流入大单成交量 |
| netInflowMediumVolume | int | 净流入中单成交量 |
| netInflowSmallVolume | int | 净流入小单成交量 |
| bidMostAmountDx | float | 主买特大单成交额增量 |
| bidBigAmountDx | float | 主买大单成交额增量 |
| bidMediumAmountDx | float | 主买中单成交额增量 |
| bidSmallAmountDx | float | 主买小单成交额增量 |
| bidTotalAmountDx | float | 主买累计成交额增量 |
| offMostAmountDx | float | 主卖特大单成交额增量 |
| offBigAmountDx | float | 主卖大单成交额增量 |
| offMediumAmountDx | float | 主卖中单成交额增量 |
| offSmallAmountDx | float | 主卖小单成交额增量 |
| offTotalAmountDx | float | 主卖累计成交额增量 |
| unactiveBidMostAmountDx | float | 被动买特大单成交额增量 |
| unactiveBidBigAmountDx | float | 被动买大单成交额增量 |
| unactiveBidMediumAmountDx | float | 被动买中单成交额增量 |
| unactiveBidSmallAmountDx | float | 被动买小单成交额增量 |
| unactiveBidTotalAmountDx | float | 被动买累计成交额增量 |
| unactiveOffMostAmountDx | float | 被动卖特大单成交额增量 |
| unactiveOffBigAmountDx | float | 被动卖大单成交额增量 |
| unactiveOffMediumAmountDx | float | 被动卖中单成交额增量 |
| unactiveOffSmallAmountDx | float | 被动卖小单成交额增量 |
| unactiveOffTotalAmountDx | float | 被动卖累计成交额增量 |
| netInflowMostAmountDx | float | 净流入超大单成交额增量 |
| netInflowBigAmountDx | float | 净流入大单成交额增量 |
| netInflowMediumAmountDx | float | 净流入中单成交额增量 |
| netInflowSmallAmountDx | float | 净流入小单成交额增量 |
| bidMostVolumeDx | int | 主买特大单成交量增量 |
| bidBigVolumeDx | int | 主买大单成交量增量 |
| bidMediumVolumeDx | int | 主买中单成交量增量 |
| bidSmallVolumeDx | int | 主买小单成交量增量 |
| bidTotalVolumeDx | int | 主买累计成交量增量 |
| offMostVolumeDx | int | 主卖特大单成交量增量 |
| offBigVolumeDx | int | 主卖大单成交量增量 |
| offMediumVolumeDx | int | 主卖中单成交量增量 |
| offSmallVolumeDx | int | 主卖小单成交量增量 |
| offTotalVolumeDx | int | 主卖累计成交量增量 |
| unactiveBidMostVolumeDx | int | 被动买特大单成交量增量 |
| unactiveBidBigVolumeDx | int | 被动买大单成交量增量 |
| unactiveBidMediumVolumeDx | int | 被动买中单成交量增量 |
| unactiveBidSmallVolumeDx | int | 被动买小单成交量增量 |
| unactiveBidTotalVolumeDx | int | 被动买累计成交量增量 |
| unactiveOffMostVolumeDx | int | 被动卖特大单成交量增量 |
| unactiveOffBigVolumeDx | int | 被动卖大单成交量增量 |
| unactiveOffMediumVolumeDx | int | 被动卖中单成交量增量 |
| unactiveOffSmallVolumeDx | int | 被动卖小单成交量增量 |
| unactiveOffTotalVolumeDx | int | 被动卖累计成交量增量 |
| netInflowMostVolumeDx | int | 净流入超大单成交量增量 |
| netInflowBigVolumeDx | int | 净流入大单成交量增量 |
| netInflowMediumVolumeDx | int | 净流入中单成交量增量 |
| netInflowSmallVolumeDx | int | 净流入小单成交量增量 |

###### #l2orderqueue - Level2委买委卖队列

##### #交易类

###### #Account - 账户对象

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| m_strAccountID | str | 资金账号，用于识别不同的资金账户 |
| m_nBrokerType | int | 账号类型，表示账号的具体种类 |
| m_dMaxMarginRate | float | 保证金比率，通常用于期货账号 |
| m_dFrozenMargin | float | 冻结保证金，指投资者在交易中被冻结的保证金金额 |
| m_dFrozenCash | float | 冻结金额，指投资者在交易中被冻结的资金金额 |
| m_dFrozenCommission | float | 冻结手续费，指投资者在交易中被冻结的手续费金额 |
| m_dRisk | float | 风险度，指投资者账户的风险程度 |
| m_dNav | float | 单位净值，用于表示基金的净值 |
| m_dPreBalance | float | 期初权益，指期初时账户的资金金额 |
| m_dBalance | float | 总资产，表示账户的总资金金额 |
| m_dAvailable | float | 可用金额，指账户中可用于交易和提取的资金金额 |
| m_dCommission | float | 手续费 (旧版本为 m_dComission) |
| m_dPositionProfit | float | 持仓盈亏，指当前持有的证券或期货合约的盈亏金额 |
| m_dCloseProfit | float | 平仓盈亏，在期货交易中表示已经平仓的交易的盈亏金额 |
| m_dCashIn | float | 出入金净值，表示账户中出入金的净额 |
| m_dCurrMargin | float | 当前使用的保证金金额 |
| m_dInitBalance | float | 初始权益，指账户初始时的权益金额 |
| m_strStatus | str | 状态，表示账户的当前状态 |
| m_dInitCloseMoney | float | 期初平仓盈亏，指账户初始时的平仓盈亏金额 |
| m_dInstrumentValue | float | 总市值，表示持有的证券或期货合约的总市值 |
| m_dDeposit | float | 入金，指账户中的入金金额 |
| m_dWithdraw | float | 出金，指账户中的出金金额 |
| m_dPreCredit | float | 上次信用额度，用于表示上次的信用额度 |
| m_dPreMortgage | float | 上次质押，指上次的质押金额 |
| m_dMortgage | float | 质押，指当前的质押金额 |
| m_dCredit | float | 信用额度，表示账户的信用额度 |
| m_dAssetBalance | float | 证券初始资金，表示股票账户的初始资金 |
| m_strOpenDate | str | 起始日期，表示账户的起始日期 |
| m_dFetchBalance | float | 可取金额，指账户中可取出的金额 |
| m_strTradingDate | str | 交易日，表示当前的交易日期 |
| m_dStockValue | float | 股票总市值，表示股票账户中持有的股票的总市值 |
| m_dLoanValue | float | 债券总市值，表示账户中持有的债券的总市值 |
| m_dFundValue | float | 基金总市值，包括ETF和封闭式基金在内的基金的总市值 |
| m_dRepurchaseValue | float | 回购总市值，表示账户中持有的所有回购交易的总市值 |
| m_dLongValue | float | 多单总市值，指现货账户中多单持仓的总市值 |
| m_dShortValue | float | 空单总市值，指现货账户中空单持仓的总市值 |
| m_dNetValue | float | 净持仓总市值，指现货账户中多单总市值减去空单总市值的差额 |
| m_dAssureAsset | float | 净资产，表示账户的净资产金额 |
| m_dTotalDebit | float | 总负债，表示账户的总负债金额 |
| m_dEntrustAsset | float | 可信资产，用于校对账户资金的准确性 |
| m_dInstrumentValueRMB | float | 总市值（人民币），指沪港通账户中的持仓证券的总市值 |
| m_dSubscribeFee | float | 申购费，指申购基金时支付的费用 |
| m_dGoldValue | float | 库存市值，表示黄金现货账户中黄金库存的市值 |
| m_dGoldFrozen | float | 现货冻结，表示黄金现货账户中被冻结的黄金金额 |
| m_dMargin | float | 占用保证金，用于维持保证金 |
| m_strMoneyType | str | 币种，表示账户的资金所使用的货币种类 |
| m_dPurchasingPower | float | 购买力，指账户可用于购买投资品的金额 |
| m_dRawMargin | float | 原始保证金，指期货账户中的原始保证金金额 |
| m_dBuyWaitMoney | float | 买入待交收金额（元），指账户中买入股票但尚未交收的金额 |
| m_dSellWaitMoney | float | 卖出待交收金额（元），指账户中卖出股票但尚未交收的金额 |
| m_dReceiveInterestTotal | float | 本期间应计利息，指账户本期间内应计的利息金额 |
| m_dRoyalty | float | 权利金收支，指期货期权交易中的权利金收支金额 |
| m_dFrozenRoyalty | float | 冻结权利金，指期货期权交易中被冻结的权利金金额 |
| m_dRealUsedMargin | float | 实时占用保证金，用于股票期权交易中表示实时占用的保证金金额 |
| m_dRealRiskDegree | float | 实时风险度，用于股票期权交易中表示实时的风险度 |

###### #Order - 委托对象

| 字段 | 数据类型 | 解释 |
| --- | --- | --- |
| m_strAccountID | str | 资金账号，账号，账号，资金账号 |
| m_strExchangeID | str | 证券市场 |
| m_strExchangeName | str | 交易市场 |
| m_strProductID | str | 品种代码 |
| m_strProductName | str | 品种名称 |
| m_strInstrumentID | str | 证券代码 |
| m_strInstrumentName | str | 证券名称，合约名称 |
| m_nRef | int | 订单编号 |
| m_strOrderRef | str | 内部委托号，下单引用等于股票的内部委托号 |
| m_nOrderPriceType | int | EBrokerPriceType 类型，例如市价单、限价单在新窗口打开 |
| m_nDirection | int | EEntrustBS 类型，操作，多空，期货多空，股票买卖永远是 48，其他的 dir 同理 |
| m_nOffsetFlag | int | EOffset_Flag_Type类型，买卖/开平，用此字段区分股票买卖，期货开、平仓，期权买卖等 |
| m_nHedgeFlag | int | EHedge_Flag_Type 类型，投保 |
| m_dLimitPrice | float | 委托价格，限价单的限价，即报价 |
| m_nVolumeTotalOriginal | int | 委托数量，最初的委托数量 |
| m_nOrderSubmitStatus | int | EEntrustSubmitStatus 类型，报单状态，提交状态，股票中不需要报单状态 |
| m_strOrderSysID | str | 合同编号，委托号 |
| m_nOrderStatus | int | EEntrustStatus，委托状态 |
| m_nVolumeTraded | int | 成交数量，已成交量 |
| m_nVolumeTotal | int | 委托剩余量，当前总委托量，股票中表示总委托量减去成交量 |
| m_nErrorID | int | 状态ID |
| m_strErrorMsg | str | 状态信息 |
| m_nTaskId | int | 任务号 |
| m_dFrozenMargin | float | 冻结金额，冻结保证金 |
| m_dFrozenCommission | float | 冻结手续费 |
| m_strInsertDate | str | 委托日期，报单日期 |
| m_strInsertTime | str | 委托时间 |
| m_dTradedPrice | float | 成交均价（股票） |
| m_dCancelAmount | float | 已撤数量 |
| m_strOptName | str | 买卖标记，展示委托属性的中文 |
| m_dTradeAmount | float | 成交金额，期货的计算方式为均价乘以数量乘以合约乘数 |
| m_eEntrustType | int | EEntrustTypes，委托类别 |
| m_strCancelInfo | str | 废单原因 |
| m_strUnderCode | str | 标的证券代码 |
| m_eCoveredFlag | int | 备兑标记，'0’表示非备兑，'1’表示备兑 |
| m_dOrderPriceRMB | float | 委托价格（人民币），目前用于港股通 |
| m_dTradeAmountRMB | float | 成交金额（人民币），目前用于港股通 |
| m_dReferenceRate | float | 汇率，目前用于港股通 |
| m_strCompactNo | str | 合约编号 |
| m_eCashgroupProp | int | EXTCompactBrushSource类型，头寸来源 |
| m_dShortOccupedMargin | float | 预估在途占用保证金，用于期权 |
| m_strXTTrade | str | 是否是迅投交易 |
| m_strAccountKey | str | 账号key，唯一区别不同账号的key |
| m_strRemark | str | 投资备注 |

###### #Deal - 成交对象

| 字段 | 数据类型 | 解释 |
| --- | --- | --- |
| m_strAccountID | str | 资金账号 |
| m_strExchangeID | str | 证券市场 |
| m_strExchangeName | str | 交易市场 |
| m_strProductID | str | 品种代码 |
| m_strProductName | str | 品种名称 |
| m_strInstrumentID | str | 证券代码 |
| m_strInstrumentName | str | 证券名称 |
| m_strTradeID | str | 成交编号 |
| m_strOrderRef | str | 下单引用，等于股票的内部委托号 |
| m_strOrderSysID | str | 合同编号，报单编号，委托号 |
| m_nDirection | int | EEntrustBS，买卖方向 对于股票该值始终是48在新窗口打开 |
| m_nOffsetFlag | int | EOffset_Flag_Type，买卖/开平，用此字段区分股票买卖，期货开、平仓，期权买卖等在新窗口打开 |
| m_nHedgeFlag | int | EHedge_Flag_Type 类型，投保在新窗口打开 |
| m_dPrice | float | 成交均价 |
| m_nVolume | int | 成交量，期货单位手，股票做到股 |
| m_strTradeDate | str | 成交日期 |
| m_strTradeTime | str | 成交时间 |
| m_dCommission | float | 手续费 (旧版本为m_dComission) |
| m_dTradeAmount | float | 成交额，期货 = 均价 * 量 * 合约乘数 |
| m_nTaskId | int | 任务号 |
| m_nOrderPriceType | int | EBrokerPriceType 类型，例如市价单、限价单在新窗口打开 |
| m_strOptName | str | 买卖标记，展示委托属性的中文 |
| m_eEntrustType | int | EEntrustTypes，委托类别在新窗口打开 |
| m_eFutureTradeType | int | EFutureTradeType 类型，成交类型在新窗口打开 |
| m_nRealOffsetFlag | int | EOffset_Flag_Type 类型，实际开平，主要是区分平今和平昨在新窗口打开 |
| m_eCoveredFlag | int | ECoveredFlag类型，备兑标记 '0' - 非备兑，'1' - 备兑 |
| m_nCloseTodayVolume | int | 平今量，不显示 |
| m_dOrderPriceRMB | float | 委托价格（人民币），目前用于港股通 |
| m_dPriceRMB | float | 成交价格（人民币），目前用于港股通 |
| m_dTradeAmountRMB | float | 成交金额（人民币），目前用于港股通 |
| m_dReferenceRate | float | 汇率，目前用于港股通 |
| m_strXTTrade | str | 是否是迅投交易 |
| m_strCompactNo | str | 合约编号 |
| m_dCloseProfit | float | 平仓盈亏，目前用于外盘 |
| m_strRemark | str | 投资备注 |
| m_strAccountKey | str | 账号key，唯一区别不同账号的key |
| m_nRef | int | 订单编号 |

###### #Position - 持仓对象

| 字段名 | 数据类型 | 含义 |
| --- | --- | --- |
| m_strAccountID | string | 资金账号 |
| m_strExchangeID | string | 证券市场 |
| m_strExchangeName | string | 市场名称 |
| m_strProductID | string | 品种代码 |
| m_strProductName | string | 品种名称 |
| m_strInstrumentID | string | 证券代码 |
| m_strInstrumentName | string | 证券名称 |
| m_nHedgeFlag | int | EHedge_Flag_Type 类型，投保 ，股票不适用在新窗口打开 |
| m_nDirection | int | EEntrustBS，买卖方向 对于股票该值始终是48在新窗口打开 |
| m_strOpenDate | string | 开仓日期 股票此字段无效 |
| m_strTradeID | string | 成交号，最初开仓位的成交 |
| m_nVolume | int | 当前拥股/持仓量 |
| m_dOpenPrice | float | 持仓成本 ；持仓成本 = (总买入金额 - 总卖出金额) / 剩余数量 |
| m_strTradingDay | string | 在实盘运行中是当前交易日，在回测中是股票最后交易过的日期 |
| m_dMargin | float | 使用的保证金，历史的直接用ctp的，新的自己用成本价存量系数算，股票不适用 |
| m_dOpenCost | float | 开仓成本，等于成本价*第一次建仓的量，后续减持会影响，不算手续费，股票不适用 |
| m_dSettlementPrice | float | 最新结算价/当前价 |
| m_nCloseVolume | int | 平仓量（对于股票不适用） |
| m_dCloseAmount | float | 平仓额（对于股票不适用） |
| m_dFloatProfit | float | 浮动盈亏 |
| m_dCloseProfit | float | 平仓盈亏（对于股票不适用） |
| m_dMarketValue | float | 市值/合约价值 |
| m_dPositionCost | float | 持仓成本（对于股票不适用） |
| m_dPositionProfit | float | 持仓盈亏（对于股票不适用） |
| m_dLastSettlementPrice | float | 最新结算价（对于股票不适用） |
| m_dInstrumentValue | float | 合约价值（对于股票不适用） |
| m_bIsToday | bool | 是否今仓 |
| m_strStockHolder | string | 股东账号 |
| m_nFrozenVolume | int | 冻结数量 |
| m_nCanUseVolume | int | 可用数量 |
| m_nOnRoadVolume | int | 在途股份 |
| m_nYesterdayVolume | int | 昨夜拥股 |
| m_dLastPrice | float | 最新价/当前价 |
| m_dAvgOpenPrice | float | 开仓均价（对于股票不适用） |
| m_dProfitRate | float | 盈亏比例 |
| m_eFutureTradeType | int | EFutureTradeType 类型，成交类型在新窗口打开 |
| m_strExpireDate | string | 到期日（针对逆回购） |
| m_strComTradeID | string | 组合成交号 |
| m_nLegId | int | 组合序号 |
| m_dTotalCost | float | 累计成本（自定义，股票信用用到） |
| m_dSingleCost | float | 单股成本（自定义，股票信用用 |
| m_nCoveredVolume | int | 备兑数量，用于个股期权 |
| m_eSideFlag | int | 持仓类型 ，用于个股期权，标记 '0' - 权利，'1' - 义务，'2' - '备兑' |
| m_dReferenceRate | float | 汇率，目前用于港股通 |
| m_dStructFundVol | float | 分级基金可用（可分拆或可合并） |
| m_dRedemptionVolume | float | 分级基金可赎回量 |
| m_nPREnableVolume | int | 申赎可用量（记录当日申购赎回的股票或基金数量） |
| m_dRealUsedMargin | float | 实时占用保证金，用于期权 |
| m_dRoyalty | float | 权利金 |
| m_dStockLastPrice | float | 标的证券最新价，用于期权 |
| m_dStaticHoldMargin | float | 静态持仓占用保证金，用于期权 |
| m_nOptCombUsedVolume | int | 期权组合占用数量 |
| m_nEnableExerciseVolume | int | 能够行使的数量，用于个股期权 |
| m_strAccountKey | string | 账号key，唯一区别不同账号的key |

###### #PositionStatistics - 持仓统计对象

| 字段名 | 数据类型 | 描述 |
| --- | --- | --- |
| m_strAccountID | string | 账号 |
| m_strExchangeID | string | 市场代码 |
| m_strExchangeName | string | 市场名称 |
| m_strProductID | string | 品种代码 |
| m_strInstrumentID | string | 合约代码 |
| m_strInstrumentName | string | 合约名称 |
| m_nDirection | int | 多空 |
| m_nHedgeFlag | int | 投保 |
| m_nPosition | int | 持仓 |
| m_nYestodayPosition | int | 昨仓 |
| m_nTodayPosition | int | 今仓 |
| m_nCanCloseVol | int | 可平 |
| m_dPositionCost | float | 持仓成本 |
| m_dAvgPrice | float | 持仓均价 |
| m_dPositionProfit | float | 持仓盈亏 |
| m_dFloatProfit | float | 浮动盈亏 |
| m_dOpenPrice | float | 开仓均价 |
| m_dUsedMargin | float | 已使用保证金 |
| m_dUsedCommission | float | 已使用的手续费 |
| m_dFrozenMargin | float | 冻结保证金 |
| m_dFrozenCommission | float | 冻结手续费 |
| m_dInstrumentValue | float | 市值，合约价值 |
| m_nOpenTimes | int | 开仓次数 |
| m_nOpenVolume | int | 总开仓量 中间平仓不减 |
| m_nCancelTimes | int | 撤单次数 |
| m_dLastPrice | float | 最新价 |
| m_dRiseRatio | float | 当日涨幅 |
| m_strProductName | string | 产品名称 |
| m_dRoyalty | float | 权利金市值 |
| m_strExpireDate | string | 到期日 |
| m_dAssestWeight | float | 资产占比 |
| m_dIncreaseBySettlement | float | 当日涨幅（结） |
| m_dMarginRatio | float | 保证金占比 |
| m_dFloatProfitDivideByUsedMargin | float | 浮盈比例（保证金） |
| m_dFloatProfitDivideByBalance | float | 浮盈比例（动态权益） |
| m_dTodayProfitLoss | float | 当日盈亏（结） |
| m_nYestodayInitPosition | int | 昨日持仓 |
| m_dFrozenRoyalty | float | 冻结权利金 |
| m_dTodayCloseProfitLoss | float | 当日盈亏（收） |
| m_dCloseProfit | float | 平仓盈亏 |
| m_strFtProductName | string | 品种名称 |
| m_dOpenCost | float | 开仓成本 |

###### #CCreditAccountDetail - 信用账号对象(非查柜台)

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| m_strAccountID | str | 资金账号 |
| m_nBrokerType | int | 账号类型，1-期货账号，2-股票账号，3-信用账号，5-期货期权账号，6-股票期权账号，7-沪港通账号，11-深港通账号 |
| m_strAccountKey | str | 唯一区别不同账号的key |
| m_dMaxMarginRate | float | 保证金比率，股票的保证金率等于1 |
| m_dFrozenMargin | float | 冻结保证金，外源性，股票的保证金就是冻结资金，股票不适用 |
| m_dFrozenCash | float | 冻结金额，内外源冻结保证金和手续费四个的和 |
| m_dFrozenCommission | float | 冻结手续费，外源性冻结资金源 |
| m_dRisk | float | 风险度，冻结资金/可用资金 |
| m_dNav | float | 单位净值 |
| m_dPreBalance | float | 期初权益，也叫静态权益，股票不适用 |
| m_dBalance | float | 总资产，动态权益，即市值 |
| m_dAvailable | float | 可用金额 |
| m_dCommission | float | 手续费(旧版本为 m_dComission) |
| m_dPositionProfit | float | 持仓盈亏 |
| m_dCloseProfit | float | 平仓盈亏，股票不适用 |
| m_dCashIn | float | 出入金净值 |
| m_dCurrMargin | float | 当前使用的保证金，股票不适用 |
| m_dInitBalance | float | 初始权益 |
| m_strStatus | str | 状态 |
| m_dInitCloseMoney | float | 期初平仓盈亏，初始平仓盈亏 |
| m_dInstrumentValue | float | 总市值，合约价值，合约价值 |
| m_dDeposit | float | 入金 |
| m_dWithdraw | float | 出金 |
| m_dPreCredit | float | 上次信用额度，股票不适用 |
| m_dPreMortgage | float | 上次质押，股票不适用 |
| m_dMortgage | float | 质押，股票不适用 |
| m_dCredit | float | 信用额度，股票不适用 |
| m_dAssetBalance | float | 证券初始资金，股票不适用 |
| m_strOpenDate | str | 起始日期股票不适用 |
| m_dFetchBalance | float | 可取金额 |
| m_strTradingDate | str | 交易日 |
| m_dStockValue | float | 股票总市值，期货没有 |
| m_dLoanValue | float | 债券总市值，期货没有 |
| m_dFundValue | float | 基金总市值，包括 ETF 和封闭式基金，期货没有 |
| m_dRepurchaseValue | float | 回购总市值，所有回购，期货没有 |
| m_dLongValue | float | 多单总市值，现货没有 |
| m_dShortValue | float | 单总市值，现货没有 |
| m_dNetValue | float | 净持仓总市值，净持仓市值 = 多 - 空 |
| m_dAssureAsset | float | 净资产 |
| m_dEntrustAsset | float | 可信资产，用于校对 |
| m_dInstrumentValueRMB | float | 总市值（人民币），沪港通 |
| m_dSubscribeFee | float | 申购费，申购费 |
| m_dGoldValue | float | 库存市值，黄金现货库存市值 |
| m_dGoldFrozen | float | 现货冻结，黄金现货冻结 |
| m_dMargin | float | 占用保证金，维持保证金 |
| m_strMoneyType | str | 币种 |
| m_dPurchasingPower | float | 购买力，盈透购买力 |
| m_dRawMargin | float | 原始保证金 |
| m_dBuyWaitMoney | float | 买入待交收金额（元），买入待交收 |
| m_dSellWaitMoney | float | 卖出待交收金额（元），卖出待交收 |
| m_dReceiveInterestTotal | float | 本期间应计利息 |
| m_dRoyalty | float | 权利金收支，期货期权用 |
| m_dFrozenRoyalty | float | 冻结权利金，期货期权用 |
| m_dRealUsedMargin | float | 实时占用保证金，用于股票期权 |
| m_dRealRiskDegree | float | 实时风险度 |
| m_dPerAssurescaleValue | float | 个人维持担保比例 |
| m_dEnableBailBalance | float | 可用保证金 |
| m_dUsedBailBalance | float | 已用保证金 |
| m_dAssureEnbuyBalance | float | 可买担保品资金 |
| m_dFinEnbuyBalance | float | 可买标的券资金 |
| m_dSloEnrepaidBalance | float | 可还券资金 |
| m_dFinEnrepaidBalance | float | 可还款资金 |
| m_dFinMaxQuota | float | 融资授信额度 |
| m_dFinEnableQuota | float | 融资可用额度 |
| m_dFinUsedQuota | float | 融资已用额度 |
| m_dFinUsedBail | float | 融资已用保证金额 |
| m_dFinCompactBalance | float | 融资合约金额 |
| m_dFinCompactFare | float | 融资合约费用 |
| m_dFinCompactInterest | float | 融资合约利息 |
| m_dFinMarketValue | float | 融资市值 |
| m_dFinIncome | float | 融资合约盈亏 |
| m_dSloMaxQuota | float | 融券授信额度 |
| m_dSloEnableQuota | float | 融券可用额度 |
| m_dSloUsedQuota | float | 融券已用额度 |
| m_dSloUsedBail | float | 融券已用保证金额 |
| m_dSloCompactBalance | float | 融券合约金额 |
| m_dSloCompactFare | float | 融券合约费用 |
| m_dSloCompactInterest | float | 融券合约利息 |
| m_dSloMarketValue | float | 融券市值 |
| m_dSloIncome | float | 融券合约盈亏 |
| m_dOtherFare | float | 其它费用 |
| m_dUnderlyMarketValue | float | 标的证券市值 |
| m_dFinEnableBalance | float | 可融资金额 |
| m_dDiffEnableBailBalance | float | 可用保证金调整值 |
| m_dBuySecuRepayFrozenMargin | float | 买券还券冻结资金 |
| m_dBuySecuRepayFrozenCommission | float | 买券还券冻结手续费 |
| m_dSpecialEnableBalance | float | 专项可融金额 |
| m_dEncumberedAssets | float | 担保资产 |
| m_dSloSellBalance | float | 融券卖出资金 |
| m_dDiffAssureEnbuyBalance | float | 可买担保品资金调整值 |
| m_dDiffFinEnbuyBalance | float | 可买标的券资金调整值 |
| m_dDiffFinEnrepaidBalance | float | 可还款资金调整值 |
| m_dOtherRealCompactBalance | float | 其他负债合约金额 |
| m_dOtherFinCompactInterest | float | 其他负债合约利息金额 |
| m_dUsedSloSellBalance | float | 已用融券卖出资金 |
| m_dFetchAssetBalance | float | 可提出资产总额 |
| m_dTotalEnableQuota | float | 可用总信用额度 |
| m_dTotalUsedQuota | float | 已用总信用额度 |
| m_dDebtProfit | float | 负债总浮盈 |
| m_dDebtLoss | float | 负债总浮亏 |
| m_nContractEndDate | int | 合同到期日期 |
| m_dFinDebt | float | 融资负债 |
| m_dFinProfitAmortized | float | 融资浮盈折算 |
| m_dSloProfit | float | 融券浮盈 |
| m_dSloProfitAmortized | float | 融券浮盈折算 |
| m_dFinLoss | float | 融资浮亏 |
| m_dSloLoss | float | 融券浮亏 |

###### #CCreditDetail - 两融资金信息(查柜台)

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| m_dPerAssurescaleValue | float | 维持担保比例 |
| m_dBalance | float | 总资产 |
| m_dTotalDebt | float | 总负债 |
| m_dAssureAsset | float | 净资产 |
| m_dMarketValue | float | 总市值 |
| m_dEnableBailBalance | float | 可用保证金 |
| m_dAvailable | float | 可用资金 |
| m_dFinDebt | float | 融资负债 |
| m_dFinDealAvl | float | 融资本金 |
| m_dFinFee | float | 融资息费 |
| m_dSloDebt | float | 融券负债 |
| m_dSloMarketValue | float | 融券市值 |
| m_dSloFee | float | 融券息费 |
| m_dOtherFare | float | 其它费用 |
| m_dFinMaxQuota | float | 融资授信额度 |
| m_dFinEnableQuota | float | 融资可用额度 |
| m_dFinUsedQuota | float | 融资冻结额度 |
| m_dSloMaxQuota | float | 融券授信额度 |
| m_dSloEnableQuota | float | 融券可用额度 |
| m_dSloUsedQuota | float | 融券冻结额度 |
| m_dSloSellBalance | float | 融券卖出资金 |
| m_dUsedSloSellBalance | float | 已用融券卖出资金 |
| m_dSurplusSloSellBalance | float | 剩余融券卖出资金 |
| m_dStockValue | float | 股票市值 |
| m_dFundValue | float | 基金市值 |
| error | string | 错误信息 |

###### #CreditSloEnableAmount - 可融券明细对象

提示

由于字段m_dSloRatio、m_dSloStatus提供来源和取担保品明细get_assure_contract重复，字段在2021年9月移除，后续用担保品明细接口获取,具体见担保标的对象字段说明在新窗口打开

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| m_nPlatformID | int | 平台号 |
| m_strBrokerID | string | 经纪公司编号 |
| m_strBrokerName | string | 经纪公司 |
| m_strAccountID | string | 资金账号 |
| m_strExchangeID | string | 交易所 |
| m_strInstrumentID | string | 证券代码 |
| m_nEnableAmount | int | 融券可融数量 |
| m_eQuerySloType | enum | EXTSloTypeQueryMode在新窗口打开，查询类型 |

###### #StkCompacts - 负债合约对象

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| m_strAccountID | string | 资金账号，账号，账号，资金账号 |
| m_strExchangeID | string | 交易所 |
| m_strInstrumentID | string | 证券代码 |
| m_strExchangeName | string | 交易所名称 |
| m_strInstrumentName | string | 股票名称 |
| m_nOpenDate | int | 合约开仓日期 |
| m_strCompactId | string | 合约编号 |
| m_dCrdtRatio | float | 融资融券保证金比例 |
| m_strEntrustNo | string | 委托编号 |
| m_dEntrustPrice | float | 委托价格 |
| m_nEntrustVol | int | 委托数量 |
| m_nBusinessVol | int | 合约开仓数量 |
| m_dBusinessBalance | float | 合约开仓金额 |
| m_dBusinessFare | float | 合约开仓费用 |
| m_eCompactType | enum | EXTCompactType在新窗口打开，合约类型 |
| m_eCompactStatus | enum | EXTCompactStatus在新窗口打开，合约状态 |
| m_dRealCompactBalance | float | 未还合约金额 |
| m_nRealCompactVol | int | 未还合约数量 |
| m_dRealCompactFare | float | 未还合约费用 |
| m_dRealCompactInterest | float | 未还合约利息 |
| m_dRepaidInterest | float | 已还利息 |
| m_nRepaidVol | int | 已还数量 |
| m_dRepaidBalance | float | 已还金额 |
| m_dCompactInterest | float | 合约总利息 |
| m_dUsedBailBalance | float | 占用保证金 |
| m_dYearRate | float | 合约年利率 |
| m_nRetEndDate | int | 归还截止日 |
| m_strDateClear | string | 了结日期 |
| m_strPositionStr | string | 定位串 |
| m_dPrice | float | 最新价 |
| m_nOpenTime | int | 合约开仓时间 |
| m_nCancelVol | int | 合约撤单数量 |
| m_eCashgroupProp | enum | EXTCompactBrushSource在新窗口打开，头寸来源 |
| m_dUnRepayBalance | float | 负债金额 |
| m_nRepayPriority | int | 偿还优先级 |
| m_dRealDefaultInterest | float | 未还罚息 |
| m_dOtherRealCompactBalance | float | 其他负债合约金额 |
| m_dOtherRealCompactInterest | float | 其他负债合约利息金额 |

###### #StkSubjects - 担保标的对象

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| m_nPlatformID | int | 平台号//目前主要用于区别不同的行情，根据此来选择对应行情 |
| m_strBrokerID | string | 经纪公司编号 |
| m_strBrokerName | string | 经纪公司名称 |
| m_strExchangeID | string | 交易所 |
| m_strInstrumentID | string | 证券代码 |
| m_dSloRatio | float | 融券保证金比例 |
| m_eSloStatus | enum | EXTSubjectsStatus在新窗口打开，融券状态 |
| m_dFinRatio | float | 融资保证金比例 |
| m_eFinStatus | enum | EXTSubjectsStatus在新窗口打开，融资状态 |
| m_strAccountID | string | 资金账号 |
| m_eCreditFundCtl | enum | EXTCreditFundCtl在新窗口打开，融资交易控制 |
| m_eCreditStkCtl | enum | EXTCreditStkCtl在新窗口打开，融券交易控制 |
| m_eAssureStatus | enum | EXTSubjectsStatus在新窗口打开，是否可做担保 |
| m_dAssureRatio | float | 担保品折算比例 |

###### #PassorderArguments - 下单函数参数对象

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| opType | int | passorder的opType参数 |
| orderType | int | passorder的orderType参数 |
| accountID | string | 资金账号 |
| orderCode | string | 交易代码 |
| prType | int | passorder的prType，价格类型 |
| modelPrice | float | 下单价格 |
| modelVolume | int | 下单量（手数或股数） |
| strategyName | string | 策略名 _ &&& _ 投资备注 |

###### #CTaskDetail - 任务对象

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| m_nTaskId | int | 任务号 |
| m_eStatus | enum | 任务状态ETaskStatus类型,见ETaskStatus说明在新窗口打开 |
| m_strMsg | string | 任务状态消息 |
| m_startTime | int | 任务开始时间, 时间戳类型 |
| m_endTime | int | 任务结束时间, 时间戳类型 |
| m_cancelTime | int | 任务取消时间 |
| m_nBusinessNum | int | 已成交量 |
| m_nGroupId | int | 组合Id |
| m_stockCode | string | 下单代码(不针对组合下单) |
| m_strAccountID | string | 下单用户(单用户下单) |
| m_eOperationType | enum | 下单操作：开平、多空……EOperationType类型, 见EOperationType说明在新窗口打开 |
| m_eOrderType | enum | 算法交易、普通交易EOrderType类型, 见EOrderType说明在新窗口打开 |
| m_ePriceType | enum | 报价方式：对手、最新……EPriceType类型见EPriceType说明在新窗口打开 |
| m_dFixPrice | float | 委托价 |
| m_nNum | int | 委托量 |
| m_strRemark | string | 投资备注 |

###### #CLockPosition - 期权标的持仓

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| m_strAccountID | string | 账号名 |
| m_strExchangeID | string | 交易所 |
| m_strExchangeName | string | 交易所名 |
| m_strInstrumentID | string | 标的代码 |
| m_strInstrumentName | string | 标的名称 |
| m_totalVol | int | 总持仓量 |
| m_lockVol | int | 可用锁定量 |
| m_unlockVol | int | 未锁定量 |
| m_coveredVol | int | 备兑量 |
| m_nOnRoadcoveredVol | int | 在途备兑量 |

###### #CStkOptCombPositionDetail - 期权组合持仓

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| m_strAccountID | string | 账号名 |
| m_strExchangeID | string | 交易所 |
| m_strExchangeName | string | 交易所名 |
| m_strContractAccount | string | 合约账号 |
| m_strCombID | string | 组合编号 |
| m_strCombCode | string | 组合策略编码 |
| m_strCombCodeName | string | 组合策略名称 |
| m_nVolume | int | 持仓量 |
| m_nFrozenVolume | int | 冻结数量 |
| m_nCanUseVolume | int | 可用数量 |
| m_strFirstCode | string | 合约一 |
| m_eFirstCodeType | enum | 合约一类型 认购:48,认沽:49 |
| m_strFirstCodeName | string | 合约一名称 |
| m_eFirstCodePosType | enum | 合约一持仓类型 认购:48,义务:49,备兑:50 |
| m_nFirstCodeAmt | int | 合约一数量 |
| m_strSecondCode | string | 合约二 |
| m_eSecondCodeType | enum | 合约二类型 认购:48,认沽:49 |
| m_strSecondCodeName | string | 合约二名称 |
| m_eSecondCodePosType | enum | 合约二持仓类型 权利:48,义务:49,备兑:50 |
| m_nSecondCodeAmt | int | 合约二数量 |
| m_dCombBailBalance | float | 占用保证金 |

###### #entrustType - 委托类型

###### #openInt - 证券状态（股票）

| 编码 | 状态 |
| --- | --- |
| 0,10 | 默认为未知 |
| 1 | 停牌 |
| 11 | 开盘前S |
| 12 | 集合竞价时段C |
| 13 | 连续交易T |
| 14 | 休市B |
| 15 | 闭市E |
| 16 | 波动性中断V,例如(10006742.SHO)50ETF沽9月2300在2024/08/28 10:15:34 - 2024/08/28 10:18:34 触发熔断临时停牌，此时的openInt值为16 |
| 17 | 临时停牌P |
| 18 | 收盘集合竞价U |
| 19 | 盘中集合竞价M |
| 20 | 暂停交易至闭市N |
| 21 | 获取字段异常 |
| 22 | 盘后固定价格行情 |
| 23 | 盘后固定价格行情完毕 |

###### #openInt - 证券状态（期货）

| 编码 | 状态 |
| --- | --- |
| 0 | 默认为未知 |
| 1 | 开盘前S |
| 2 | 集合竞价时段C |
| 3 | 连续交易T |
| 4 | 休市B |
| 5 | 闭市E |



---

### #新建策略

**来源**: [https://dict.thinktrader.net/innerApi/interface_operation.html](https://dict.thinktrader.net/innerApi/interface_operation.html)



##### #新建策略

模型创建方法有三种：

方法一，在【模型研究】界面，使用系统预置的各种示例模型，点击后方“编辑”按钮，并在弹出的【策略编辑器】中以此示例模型代码为基础进行编写。

我的主页-编辑模型

方法二，在【模型研究】界面，点击新建模型，选择 Python 模型，在弹出的【策略编辑器】中从头到尾编写一个用户自己的量化模型。

模型研究-新建模型

方法三，在模型管理面板右键，选择新建模型，并选择 Python 模型。

模型管理-新建模型

##### #导入导出策略

QMT系统支持将策略以加密的模式进行导出或导入，用户可以便捷的迁移系统本地策略。

方式一.模型研究界面导入导出

方式二.模型研究界面导入导出

##### #策略编写

【策略编辑器】是迅投专门为模型开发者设计的，集成了模型列表、函数列表、函数帮助、模型基本信息、参数设置、回测参数等多个部分，拥有代码高亮、自动补全等便捷功能于一体的便捷的模型编辑、开发环境。

模型编辑页面 右侧可选择策略默认的周期、品种

编写 Python 策略需在开始时定义编码格式，如gbk。

之后可选择导入第三方库，所选第三方库要在券商管理端白名单内才可运行。

Init 方法和 handlebar 方法的定义是必须的。Init 方法会在策略运行开始时调用一次，用以初始化所需对象（包裹在 ContextInfo 对象中传递），设定股票池等。

Handlebar 方法会在历史 K 线上逐 K 线调用，系统会保存函数所做更改。

在盘中交易时间，handlebar 函数会随行情推送（tick 数据）被调用，当一个 tick 数据为所在 K 线最后一个 tick 时，此 tick 调用的 handlebar 所做的更改会被系统保存，如有交易指令，会在下一根K 线的第一个 tick 到来时发送；其他 tick 可以打印运行结果，但 handlebar 所做更改不会被保存，也不会发送交易信号。

编写创建完模型后，对应模型的基本信息和回测参数进行设置。

###### #基本信息-字段描述

| 字段 | 描述 |
| --- | --- |
| 名称 | 填写模型名称 |
| 快捷码 | 默认根据模型名称自动生成拼音首字母拼写，如需自定义可以手动进行更改，用于键盘精灵快速引用模型 |
| 说明 | 简单的说明模型功能 |
| 分类 | 保存当前模型到某个分类下面 |
| 位置 | 模型回测或运行时的位置，有副图、主图叠加、主图三种显示位置 |
| 默认周期 | 点击模型回测或运行时的默认主图周期，可手动切换 |
| 默认品种 | 点击模型回测或运行时的默认主图品种，可手动切换 |
| 复权方式 | 提供不复权、前复权、后复权、等比前复权、等比后复权 5 种复权方式 |
| 快速计算 | 限制计算范围，默认为 0 时模型运行会从模型设置的默认品种（主图）的第一根 K 线开始计算，设置为 n 则从当前 K 线再往前 n 个 K 线开始计算 |
| 刷新间隔 | 用来设置策略运行的时间间隔。设置了刷新间隔，即每隔一段时间策略按照当前行情运行一次 |
| 加密公式 | 加密后的公式只有输入密码才可以查看源代码 |
| 凭密码导出公式 | 此项只有在开启 “加密公式” 后才能生效，生效后只能使用密码导出到本地 |
| 用法注释 | 简短的说明模型使用的一些注意项，可不填 |

策略编辑器-基本信息

回测模式指策略以历史行情为依据进行运算，投资者可观察该策略在历史行情所获得的年化收益率、夏普比率、最大回撤、信息比率等指标表现。

###### #回测参数-字段描述

| 字段 | 描述 |
| --- | --- |
| 开始时间结束时间 | 设置模型回测时间区间 |
| 基准 | 设置模型收益的参考基准 |
| 初始资金 | 设置模型回测的初始资金 |
| 保证金比例 | 设置期货的保证金比例 |
| 滑点 | 设置回测撮合时的滑点，模拟真实交易的冲击成本 |
| 手续费类型 | 支持按成交额比例或者固定值计算手续费 |
| 买入印花税 | 设置买入印花税比例 |
| 卖出印花税 | 设置卖出印花税比例 |
| 最低佣金 | 设置单笔交易的最低佣金数额 |
| 买入佣金 | 设置买入标的时的佣金比例 |
| 平昨佣金 | 设置股票、期货平昨佣金比例 |
| 平今佣金 | 设置期货平今佣金比例 |
| 最大成交比例 | 控制回测中最大成交量不超过同期成交量*最大成交比例。可以点击此参数旁边的'？'按钮了解详情 |

策略编辑器-回测参数

使用者也可在参数设置中设置好参数值，参数名为变量名，模型中可以调用。最新值为变量默认值，运行/回测模式使用。

其中最小 / 最大 / 步长项，为遍历参数。初始项可不填。最小 / 最大都是包含在遍历区间内的，如图所示三个变量，测评时会遍历（20-3+1）[（160-140）/10+1][（-150+250）/10+1] 种组合。

策略编辑器-参数设置

点击公式测评，可选择回测模式支持的指标，如单位净值，最大回撤等，作为评价标准。

策略编辑器-公式评测

点击优化，评测结果弹窗显示不同参数变量组合下的回测结果，根据结果选择最优参数组合。可点击所需指标进行排序。需要注意的是，在测评之前，需要针对所选品种和周期补充数据。

##### #补充数据

在创建用户的模型之前，用户应使用客户端提供的“数据管理”功能，选择并补充模型所需的相应市场、品种以及对应周期的历史数据。

操作-数据管理

##### #策略运行

策略编写完毕后，点击编译，可保存策略。编译按钮在 Python 策略中只起保存功能，不会检查语法与引用的正误。之后点击运行可以看到策略运行效果（如有错误，会在日志输出的位置报错）。

策略编辑器-运行

如当前系统所处界面为“行情”界面或“交易”界面，点击运行之前，需在行情中手动设置好 K 线品种和周期，点击运行后，策略即可在当前主图下运行，如下图所示。

策略运行状态之一

如系统当前界面处于“我的主页”界面或“模型研究”和“模型交易”等非行情界面，点击运行时，会基于策略编辑器 - 基本信息中所设置的默认周期和默认品种运行。

策略运行状态之二

当选择的运行位置为副图时，如想关闭策略，将主图下方策略运行的附图关闭即可。

关闭运行中的策略之一

关闭运行中的策略之二

当选择的运行位置为主图叠加时，如想关闭策略，在主图上右键单击取消叠加指标即可。

当选择的运行位置为主图时，键盘精灵输入KLINE即可结束模型运行。

关闭运行中的策略之三

点击策略编辑器上放的停止按钮

##### #策略调试

如果策略运行不成功，需要进行策略调试这一步。当运行出错时，报错信息会显示在日志输出面板，以供修改调试之用。

策略调试-输出日志

##### #独立python进程

注意

在您充分理解软件使用前，不建议开启该功能

勾选此功能后，程序将把代码作为main执行脚本，不会触发init,handlebar等函数

反之，系统会import策略，按规则触发init handlebar等函数

##### #策略回测

对某一策略编译成功后，点击回测，可以通过日志输出查看模型基于历史行情数据回测情况和表现。

在回测之前，需要设置好策略回测运行的主图品种和周期，以及相关的回测参数。回测主图和周期可以在策略编辑器-基本信息中进行设置，回测开始和结束时间、基准、费率等可以在策略编辑器 - 回测参数中设置。

用户在回测前，需根据此策略回测运行的主图、周期和时间，在【数据管理】中对行情数据进行下载补充。如回测时间设置为 20180930 至 20190530 ，运行主图为 SZ.000001 平安银行日线，补充数据时可进行如下设置。

操作-数据管理

如果回测正常的话，主界面会跳转到模型设置的默认标的和默认周期界面，并输出模型绩效分析结果。

策略编辑器-模型回测

此时，可最小化或者关闭【策略编辑器】，并对回测结果进行分析，随着光标在 K 线主图上的移动，右边回测结果展示窗口会动态显示截止光标所在当日的绩效分析结果（包括年化收益，基准年化收益，单位净值，下方差，信息比率，夏普比率，波动率，索提诺比率，阿尔法系数，贝塔系数，跟踪误差，最大回撤，胜率等）、当日买入、当日卖出、持仓列表。

以上列表均可鼠标右键复制和导出数据。

回测结果分析-回测结果随十字光标移动动态展示

如需根据模型生成的买入、卖出列表进行手工交易，则可直接点击“买入'或“卖出'按钮，系统会弹出下单界面由用户进行确认后进行普通交易下单或算法交易下单。交易方式可点击卖出按钮右侧的普通交易进行切换设置。

回测结果买入

副图回测指标：提供图形化的展示，除去绩效分析的相关指标外，用户可以通过编辑模型代码自定义输出一些特色指标，鼠标右键可以选择复制模型运行结果（每一天的数据）。

回测结果分析-附图指标输出

另外，回测结果还提供了持仓分析、历史板块汇总、操作明细、日志输出等信息，方便用户进行深入分析。

说明

持仓分析：可查看光标所在当天持仓的行业分布，展示在相关行业的市值情况、盈利情况、权重以及股票数量情况，鼠标右键可以复制和导出数据；可切换对比基准，和模型持仓进行对比。

历史板块汇总：可查看模型自回测日期以来到光标所在日期该模型交易标的的汇总信息，包括累计盈亏、累计交易量、累计交易额、持仓天数等；点击选择板块，可以自行选择其常用板块进行板块的各项数据累计汇总；汇总数据均可以进行排序，鼠标右键可以复制和导出数据。

操作明细：可查看模型回测的历史每一笔交易的明细。

日志输出：可用于调试输出模型回测和运行情况。

回测结果分析-绩效分析、当日买入、当日卖出、当日持仓

回测结果分析-持仓分析

回测结果分析-历史品种汇总、历史板块汇总

回测结果分析-操作明细、日志输出

##### #回测、运行两种模式的区别

在模型编辑器中，有“回测”和“运行”两个按钮，分别代表两种模式，它们之间的区别如下：

（1）回测模式指策略以历史行情为依据，以回测参数中的开始时间、结束时间为回测时间区间进行运算，投资者可观察该策略在历史行情所获得的年化收益率、夏普比率、最大回撤、信息比率等指标表现。

（2）运行模式指策略根据实时行情信号进行运算，以主图行情开始时间到当前时间为运行区间，进行策略的模拟运行，但不进行真实的委托。

注意

如果需要向模拟/实盘柜台发送真实的委托，请将策略加入到“模型交易”中。

##### #配置/获取模拟账号

注意

提示

在投研服务平台在新窗口打开登录您的投研账号，如您没有投研账号，请先注册在新窗口打开

点击右上角的用户中心，选择下方栏目的模拟撮合按钮，可以看到您的投研模拟账号

##### #自动导出交易记录

##### #操作界面快捷键

| 操作 | 描述 |
| --- | --- |
| SHIFT+Q | 分时 K线 附图变量查看器 |
| SHIFT+G | k线 附图组合模型持仓界面 |
| SHIFT+L | k线 锁定十字线 |
| SHIFT+S | 星空图 |
| CTRL+Windows键 | 快速唤起多屏 |
| CTRL+O | 分时 K线 叠加品种 |
| CTRL+Z | 分时 K线 添加自选 |
| CTRL+M | 跳转到多股同列界面 |
| CTRL+X | 跳转到多周期同列界面 |
| CTRL+← | K线 多股同列 向左快捷移动十字线 |
| CTRL+→ | K线 多股同列 向右快捷移动十字线 |
| CTRL+R | k线 移动十字线到当前界面结尾 |
| CTRL+V | k线 切换复权方式为等比前复权/不复权 |
| CTRL+B | k线 切换复权方式为等比后复权/不复权 |
| CTRL+A | 分时 k线 浏览列表 样板股分析 |
| CTRL+E | 分时 k线 浏览列表 预警雷达 |
| ALT+数字 (1~9) | 分时 K线 设置附图指标数量 |
| ALT+← | 分时 K线 显示走势图 |
| ALT+→ | 分时 K线 显示走势图 |
| F3 | 切换到上证指数分时图 |
| F4 | 切换到深证成指分时图 |
| F5 | 切换到分时/K线图 |
| F6 | 切换到“我的自选”板块浏览列表 |
| F8 | K线 循环切换周期 |
| F10 | 个股切换财务数据界面，指数切换到成分股界面 |

##### #策略编辑器快捷键

| 操作 | 描述 |
| --- | --- |
| Ctrl+C | 复制 |
| Ctrl+X | 剪切 |
| Ctrl+V | 粘贴 |
| Ctrl+Q | 多行注释 |
| Ctrl+Z | 撤消 |
| Ctrl+Y | 恢复 |
| Ctrl+A | 全选 |
| Ctrl+F | 键查找对话框启动 |
| Ctrl+D | 复制并粘贴当行 |
| Ctrl+L | 删除当前行 |
| Ctrl+T | 当行向上移动一行 |
| Ctrl+S | 保存文件 |



---

### #函数命名规则

**来源**: [https://dict.thinktrader.net/innerApi/variable_convention.html](https://dict.thinktrader.net/innerApi/variable_convention.html)



##### #函数命名规则

##### #账号类型说明

##### #symbol_code - 代码表示

迅投代码(symbol_code)是迅投平台统一用于表示交易标的的代码 其格式为:交易标的代码.交易所代码,例如深圳证券交易所的平安银行,迅投代码为000001.SZ(不区分大小写)。代码表示可以在迅投研终端的行情列表或者按键精灵中查询。

###### #交易所代码

目前迅投研支持国内12个交易所,12个交易所的代码缩写如下:

| 交易所名称 | 迅投简称 | 显示后缀 |
| --- | --- | --- |
| 上海证券交易所 | SH | SH |
| 深圳证券交易所 | SZ | SZ |
| 北京证券交易所 | BJ | BJ |
| 香港证券交易所 | HK | HK |
| 沪港通 | HGT | HGT |
| 深港通 | SGT | SGT |
| 中国金融期货交易所 | IF | CFFEX |
| 上海期货交易所 | SF | SHFE |
| 大连商品交易所 | DF | DCE |
| 郑州商品交易所 | ZF | CZCE |
| 上海国际能源交易中心 | INE | INE |
| 广州期货交易所 | GF | GFEX |

迅投研系统目前支持一站式获取全球多市场数据，详情链接：全球市场数据在新窗口打开

###### #交易标的代码

交易标的代码是指交易所给出的交易标的代码, 包括股票（如 600000）, 期货（如 rb2011）, 期权（如 10002498）, 指数（如 000001）, 基金（如 510300）等代码。

注意

对于期货合约代码来说，我们仅对market做了简化处理，symbol仍遵守交易所标准命名规则，且严格区分大小写，例如AP401.ZF不能写成ap401.ZF,rb2401.SF不能写成RB2401.SF

#### #symbol示例

| 市场中文名 | 市场代码 | 示例代码 | 显示后缀 | 证券简称 |
| --- | --- | --- | --- | --- |
| 上交所 | SH | 600000.SH | SH | 浦发银行 |
| 深交所 | SZ | 000001.SZ | SZ | 平安银行 |
| 北交所 | BJ | 830779.BJ | BJ | 武汉蓝电 |
| 中金所 | IF | IC2311.IF | CFFEX | 中证 500 指数 2023 年 11 月期货合约 |
| 上期所 | SF | rb2311.SF | SHFE | 螺纹钢 2023 年 11 月期货合约 |
| 大商所 | DF | m2311.DF | DCE | 豆粕 2023 年 11 月期货合约 |
| 郑商所 | ZF | FG305.ZF | CZCE | 玻璃 2023 年 5 月期货合约 |
| 上海国际能源交易中心 | INE | sc2311.INE | INE | 原油 2023 年 11 月期货合约 |
| 广期所 | GF | lc2405.GF | GFEX | 碳酸锂 2024 年 05 月期货合约 |
| 上证期权 | SHO | 10005334.SHO | SH | 50ETF购12月2650 |
| 深证期权 | SZO | 90002114.SZO | SZ | 深证100ETF沽12月2700 |
| 板块指数 | BKZS | 290001.BKZS | BKZS | 工业品期货板块指数 |

###### #期货主力连续合约

仅支持回测模式下交易，期货主力连续合约为量价数据的简单拼接，未做平滑处理，如rb00.SF螺纹钢主连合约，其他[主连合约代码请参考](期货数据 | 迅投知识库 (thinktrader.net))

###### #期货加权连续合约

仅支持回测模式下交易，期货加权连续合约为迅投按照一定规则加权合成的连续合约，相比主力连续合约更加平滑,如rbJQ00.SF,其他[加权合约代码参考](期货数据 | 迅投知识库 (thinktrader.net))

##### #mode - 模式选择

迅投研终端中，策略可以以四种模式运行，分别为调试运行模式，回测模式,模拟信号模式,实盘交易模式，模式需要在运行策略时手动选择

###### #调试运行模式

调试运行模式需要在策略编辑界面点击编辑栏上方的运行，该模式下策略会以实时行情进行运算，但迅投研终端不会记录交易信号

###### #回测模式

回测模式需要在策略编辑界面点击编辑栏上方的回测，该模式下策略会以右侧栏设定的回测周期推进行情进行运算，回测模式下，发生的交易会被记录在回测结果页面

###### #模拟信号模式

模拟信号模式需要在策略交易界面，在左侧策略文件栏中选择要进行计算运行的策略，点击右侧圆形按钮选择模拟，点击三角形运行按钮后策略会以实时行情进行运算，该模式下调用的下单函数(passorder)不会产生实际交易，仅会记录交易信号在下方的策略信号栏中

###### #实盘交易模式

实盘交易模式需要在策略交易界面，在左侧策略文件栏中选择要进行计算运行的策略，点击右侧圆形按钮选择实盘，点击三角形运行按钮后策略会以实时行情进行运算，该模式下调用的下单函数(passorder)会对账户实际下单，同时交易信号会记录在下方的策略信号栏中

##### #ContextInfo - 上下文对象

###### #ContextInfo.start/ContextInfo.end - 回测开始/结束时间

注意

一、此属性只在回测模式生效；

二、仅在init中设置生效，应在init中设置完毕；

三、缺省值为策略编辑界面设定的回测时间范围；

四、回测起止时间也可在策略编辑器的回测参数面板中设置，若两处同时设置，则以代码中设置的值为准；

五、结束时间小于等于开始时间则计算范围为空。

释义

可通过此属性设定回测开始/结束的时间,以%Y-%m-%d %H:%M:%S格式传入

原型

```python
ContextInfo.start # 回测开始时间属性
ContextInfo.end # 回测结束时间属性

```

返回值none

示例

```python
#### coding:gbk
def init(ContextInfo):
	ContextInfo.start = "2017-01-01 00:00:00"# 回测开始时间为 2017-01-01
	ContextInfo.end = "2020-01-01 00:00:00"# 回测结束时间为 2020-01-01
def handlebar(ContextInfo):
	# 打印输出当前回测时间
	print(timetag_to_datetime(ContextInfo.get_bar_timetag(ContextInfo.barpos), "%Y-%m-%d %H%M%S"))

```

```python
2017-01-03 103000
2017-01-03 113000
2017-01-03 140000
2017-01-03 150000
2017-01-04 103000
2017-01-04 113000
2017-01-04 140000
2017-01-04 150000
2017-01-05 103000
2017-01-05 113000
...

```

###### #ContextInfo.capital - 设定回测初始资金

注意

此函数只支持回测模式。回测初始资金也可在策略编辑器的回测参数面板中设置，若两处同时设置，则以代码中设置的值为准。

释义设定回测初始资金，支持读写，默认为 1000000

原型

```python
ContextInfo.capital = 10000000 # 设定ContextInfo.capital 值为10000000

```

返回值float类型的数值，代表当前策略设定的回测金额

示例

```python
#### coding:gbk
def init(ContextInfo):
    ContextInfo.capital = 10000000
def handlebar(ContextInfo):
    print(ContextInfo.capital)

```

```python
10000000.0
10000000.0
10000000.0
...

```

###### #ContextInfo.period - 获取当前周期

释义获取当前周期，即基本信息中设置的默认周期，只读

原型

```python
ContextInfo.period

```

返回string,返回值含义:

| 值 | 含义 |
| --- | --- |
| '1d' | 日线 |
| '1m' | 1分钟线 |
| '3m' | 3分钟线 |
| '5m' | 5分钟线 |
| '15m' | 15分钟线 |
| '30m' | 30分钟线 |
| '1h' | 小时线 |
| '1w' | 周线 |
| '1mon' | 月线 |
| '1q' | 季线 |
| '1hy' | 半年线 |
| '1y' | 年线 |

示例

```python
#### coding:gbk
def init(ContextInfo):
    pass
def handlebar(ContextInfo):
    print(ContextInfo.period)

```

```python
1d

```

###### #ContextInfo.barpos - 获取当前运行到 K 线索引号

释义

获取主图当前运行到的 K 线索引号，只读，索引号从0开始

原型

```python
ContextInfo.barpos

```

返回值int类型值,代表着当前K线的索引号

示例

```python
#### coding:gbk
def init(ContextInfo):
    pass
def handlebar(ContextInfo):
    print(ContextInfo.barpos)

```

```python
0
1
2
3
4
5
...

```

###### #ContextInfo.time_tick_size - 获取当前图 K 线数目

释义

获取当前图 K 线bar的数量，只读

原型

```python
ContextInfo.time_tick_size

```

返回值int

示例

```python
#### coding:gbk
def init(ContextInfo):
    pass
def handlebar(ContextInfo):
    print(ContextInfo.time_tick_size)

```

```python
5297
5297
5297
5297
5297
5297
...

```

###### #ContextInfo.stockcode - 获取当前图代码

释义

获取当前主图代码，只读

原型

```python
ContextInfo.stockcode

```

返回值string：对应主图代码

示例

```python
#### coding:gbk
def init(ContextInfo):
    pass
def handlebar(ContextInfo):
    print(ContextInfo.stockcode)

```

```python
000300
000300
000300
000300
000300
...

```

###### #ContextInfo.market - 获取当前主图市场

释义

获取当前主图市场，只读

原型

```python
ContextInfo.market

```

返回值string：对应主图市场

示例

```python
#### coding:gbk
def init(ContextInfo):
    pass
def handlebar(ContextInfo):
    print(ContextInfo.market)

```

```python
SH
SH
SH
SH
SH
...

```

###### #ContextInfo.dividend_type - 获取当前主图复权处理方式

释义

获取当前主图复权处理方式

原型

```python
ContextInfo.dividend_type

```

返回值string，返回值含义：

| 值 | 含义 |
| --- | --- |
| 'none' | 不复权 |
| 'front' | 向前复权 |
| 'back' | 向后复权 |
| 'front_ratio' | 等比向前复权 |
| 'back_ratio' | 等比向后复权 |

示例

```python
#### coding:gbk
def init(ContextInfo):
    pass
def handlebar(ContextInfo):
    print(ContextInfo.dividend_type)

```

```python
front_ratio
front_ratio
front_ratio
front_ratio
front_ratio
...

```

###### #ContextInfo.benchmark - 获取回测基准标的

注意

该属性只在回测模式可用

释义获取回测基准的代码，只读

原型

```python
ContextInfo.benchmark

```

返回值string

示例

```python
#### coding:gbk
def init(ContextInfo):
    pass
def handlebar(ContextInfo):
    print(ContextInfo.benchmark)

```

```python
000300.SH
000300.SH
000300.SH
000300.SH
000300.SH
...

```

###### #ContextInfo.do_back_test - 表示当前是否为回测模式

释义

表示当前是否为回测模式，只读，默认值为 False

原型

```python
ContextInfo.do_back_test

```

返回值bool



---

### #安装路径的选择

**来源**: [https://dict.thinktrader.net/innerApi/user_attention.html](https://dict.thinktrader.net/innerApi/user_attention.html)



##### #安装路径的选择

在安装 QMT 软件时，请不要安装在C盘，以避免因权限问题导致的使用问题

若是只能安装到C盘，请在启动时选择以管理员权限启动

##### #下载python库

初次使用 QMT 时，请确保补全所需的 Python 库。安装完毕后，不要忘记重启客户端。

提示

在盘中，下载速度会很慢，建议盘前或盘后更新。

##### #关于ContextInfo

由于底层机制的限制，ContextInfo中存储的变量值将会回滚，即在对ContextInfo中的变量进行修改之后，在下一次handlebar调用时，这些修改将不会保留。具体细节请参阅常见问题在新窗口打开。因此，在完全理解ContextInfo机制之前，请避免在其中存储任何变量。

###### #推荐用法

```python
class G(): pass

g = G()

def init(ContextInfo):
    g.stock_list = ['000001.SZ']

def handlebar(ContextInfo):
    g.stock_list.append('600000.SH')


```

###### #错误用法

警告

下面的示例请勿使用

```python
def init(ContextInfo):
    ContextInfo.stock_list = ['000001.SZ']

def handlebar(ContextInfo):
    ContextInfo.stock_list.append('600000.SH')


```

##### #关于线程和进程

QMT中，python无法使用多线程和多进程，而且所有策略都在同一线程中执行，所以策略中应该尽量避免阻塞类的写法，否则会影响其他策略的执行。

##### #主图解析

如下图所示，策略执行依赖于K线图。这里所说的主图即是K线图，策略正是在K线图上运行，也是由它驱动的（也有非K线驱动的策略写法，详见快速入门）。

K线回放：策略在客户端运行时会从第一根K线开始，依次调用handlebar函数，直至最后一根K线。并且在盘中，每一个新的行情快照都会触发一次handlebar函数调用（无论主图的周期如何）。如果想要过滤掉某些K线，可以设置右侧的快速计算，或使用ContextInfo. is_last_bar ()函数进行过滤。

##### #策略运行无反应/运行报错提示 "run script failed! "

最快解决方法是点击右上角布局按钮，选择恢复默认布局

如果策略运行后无任何反应，首先检查客户端是否有其他策略正在运行，如果有，请先将其停止，然后重试。检查方法如下图所示：

提示

最后建议重启客户端

##### #数据下载

QMT提供了许多接口来依赖数据下载功能。客户端的数据下载功能如下图所示：

而且，在批量下载中可以设置定时下载，这样可以方便地每天自动下载当日的行情数据。



---

## 原生 Python (XtQuant) 教程

### #导入xtquant库时提示NO module named 'xtquant.IPythonAPiClient'

**来源**: [https://dict.thinktrader.net/nativeApi/question_function.html](https://dict.thinktrader.net/nativeApi/question_function.html)



###### #导入xtquant库时提示NO module named 'xtquant.IPythonAPiClient'

1、目前xtquant支持的python版本为 64位python3.6----3.11，请使用支持的python版本重试

###### #连接 xtquant 时失败，返回-1及解决方法

提示

不建议安装在C盘。

可以通过以下测试来验证是否有写入权限

```python

file_path = r"d:\qmt\userdata_mini\example.txt"  # 设置文件路径和名称

#### 使用open函数创建文件，并指定写入模式("w"表示写入模式)
with open(file_path, "w") as file:
    file.write("123")  # 向文件写入内容


```

如果出现PermissionError，则说明存在文件权限问题

提示

由于机制限制，同一个session的两次python进程 connect之间必须超过3秒钟

###### #执行xtdatacenter.init时提示监听58609端口失败

说明当前环境的58609端口被其他程序占用,通常是启动了两个xtdc服务导致的

方法1.可用通过指定xtdc.init(False)后,使用xtdc.listen(port)指定自己需要的端口

```python
from xtquant import xtdatacenter as xtdc 
xtdc.set_token("这里输入token")
xtdc.init(False)
port = 58601
xtdc.listen(port=port)
print(f"服务启动,开放端口：{port}")


```

方法2.关闭所有py程序，或重启电脑，再执行xtdc.init

###### #下单后，查询委托的投资备注只有前半部分

极简客户端的order_remark字段有长度限制，最大 24 个英文字符(一个中文占3个)， 超出的部分会丢弃。大qmt 没有长度限制。

###### #userdata_mini目录下，生成大量down_queue文件

该文件是xttrade指定新的session产生的文件，可以参考下方示例来控制session产生的范围，避免该文件大量产生，该文件可以删除

指定session id范围连接交易在新窗口打开



---

### #XtQuant 能提供哪些服务

**来源**: [https://dict.thinktrader.net/nativeApi/start_now.html](https://dict.thinktrader.net/nativeApi/start_now.html)



###### #XtQuant 能提供哪些服务

XtQuant是基于迅投MiniQMT衍生出来的一套完善的Python策略运行框架，对外以Python库的形式提供策略交易所需要的行情和交易相关的API接口。

###### #XtQuant 运行依赖环境

XtQuant 目前提供的库包括 64 位 Python3.6、3.7、3.8、3.9、3.10、3.11、3.12版本，不同版本的 Python 导入时会自动切换。 在运行使用 XtQuant 的程序前需要先启动 MiniQMT 客户端。

###### #XtQuant 运行逻辑

Xtdata作为行情模块，本模块旨在提供精简直接的数据满足量化交易者的数据需求，主要提供行情数据（历史和实时的K线和分笔）、财务数据、合约基础信息、板块和行业分类信息等通用的行情数据。

Xttrader作为交易模块，封装了策略交易所需要的 Python API 接口，可以和 MiniQMT 客户端交互进行报单、撤单、查询资产、查询委托、查询成交、查询持仓以及接收资金、委托、成交和持仓等变动的主推消息。



---

### #XtQuant.Xttrade 交易模块

**来源**: [https://dict.thinktrader.net/nativeApi/xttrader.html](https://dict.thinktrader.net/nativeApi/xttrader.html)



#### #XtQuant.Xttrade 交易模块

##### #版本信息

2020-09-01

2020-10-14

2020-10-21

2020-11-13

2020-11-19

2021-07-20

2022-06-27

2022-11-15

2022-11-17

2022-11-28

2023-07-17

2023-07-26

2023-08-11

2023-10-16

2023-10-20

委托结构XtOrder，成交结构XtTrade，持仓结构XtPosition新增多空字段

委托结构XtOrder，成交结构XtTrade新增交易操作字段

2023-11-03

2024-01-02

2024-02-29

2024-04-25

2024-05-24

2024-06-27

##### #快速入门

###### #创建策略

```python
#coding=utf-8
from xtquant.xttrader import XtQuantTrader, XtQuantTraderCallback
from xtquant.xttype import StockAccount
from xtquant import xtconstant


class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_disconnected(self):
        """
        连接断开
        :return:
        """
        print("connection lost")
    def on_stock_order(self, order):
        """
        委托回报推送
        :param order: XtOrder对象
        :return:
        """
        print("on order callback:")
        print(order.stock_code, order.order_status, order.order_sysid)
    def on_stock_trade(self, trade):
        """
        成交变动推送
        :param trade: XtTrade对象
        :return:
        """
        print("on trade callback")
        print(trade.account_id, trade.stock_code, trade.order_id)
    def on_order_error(self, order_error):
        """
        委托失败推送
        :param order_error:XtOrderError 对象
        :return:
        """
        print("on order_error callback")
        print(order_error.order_id, order_error.error_id, order_error.error_msg)
    def on_cancel_error(self, cancel_error):
        """
        撤单失败推送
        :param cancel_error: XtCancelError 对象
        :return:
        """
        print("on cancel_error callback")
        print(cancel_error.order_id, cancel_error.error_id, cancel_error.error_msg)
    def on_order_stock_async_response(self, response):
        """
        异步下单回报推送
        :param response: XtOrderResponse 对象
        :return:
        """
        print("on_order_stock_async_response")
        print(response.account_id, response.order_id, response.seq)
    def on_account_status(self, status):
        """
        :param response: XtAccountStatus 对象
        :return:
        """
        print("on_account_status")
        print(status.account_id, status.account_type, status.status)

if __name__ == "__main__":
    print("demo test")
    # path为mini qmt客户端安装目录下userdata_mini路径
    path = 'D:\\迅投极速交易终端 睿智融科版\\userdata_mini'
    # session_id为会话编号，策略使用方对于不同的Python策略需要使用不同的会话编号
    session_id = 123456
    xt_trader = XtQuantTrader(path, session_id)
    # 创建资金账号为1000000365的证券账号对象
    acc = StockAccount('1000000365')
    # StockAccount可以用第二个参数指定账号类型，如沪港通传'HUGANGTONG'，深港通传'SHENGANGTONG'
    # acc = StockAccount('1000000365','STOCK')
    # 创建交易回调类对象，并声明接收回调
    callback = MyXtQuantTraderCallback()
    xt_trader.register_callback(callback)
    # 启动交易线程
    xt_trader.start()
    # 建立交易连接，返回0表示连接成功
    connect_result = xt_trader.connect()
    print(connect_result)
    # 对交易回调进行订阅，订阅后可以收到交易主推，返回0表示订阅成功
    subscribe_result = xt_trader.subscribe(acc)
    print(subscribe_result)
    stock_code = '600000.SH'
    # 使用指定价下单，接口返回订单编号，后续可以用于撤单操作以及查询委托状态
    print("order using the fix price:")
    fix_result_order_id = xt_trader.order_stock(acc, stock_code, xtconstant.STOCK_BUY, 200, xtconstant.FIX_PRICE, 10.5, 'strategy_name', 'remark')
    print(fix_result_order_id)
    # 使用订单编号撤单
    print("cancel order:")
    cancel_order_result = xt_trader.cancel_order_stock(acc, fix_result_order_id)
    print(cancel_order_result)
    # 使用异步下单接口，接口返回下单请求序号seq，seq可以和on_order_stock_async_response的委托反馈response对应起来
    print("order using async api:")
    async_seq = xt_trader.order_stock_async(acc, stock_code, xtconstant.STOCK_BUY, 200, xtconstant.FIX_PRICE, 10.5, 'strategy_name', 'remark')
    print(async_seq)
    # 查询证券资产
    print("query asset:")
    asset = xt_trader.query_stock_asset(acc)
    if asset:
        print("asset:")
        print("cash {0}".format(asset.cash))
    # 根据订单编号查询委托
    print("query order:")
    order = xt_trader.query_stock_order(acc, fix_result_order_id)
    if order:
        print("order:")
        print("order {0}".format(order.order_id))
    # 查询当日所有的委托
    print("query orders:")
    orders = xt_trader.query_stock_orders(acc)
    print("orders:", len(orders))
    if len(orders) != 0:
        print("last order:")
        print("{0} {1} {2}".format(orders[-1].stock_code, orders[-1].order_volume, orders[-1].price))
    # 查询当日所有的成交
    print("query trade:")
    trades = xt_trader.query_stock_trades(acc)
    print("trades:", len(trades))
    if len(trades) != 0:
        print("last trade:")
        print("{0} {1} {2}".format(trades[-1].stock_code, trades[-1].traded_volume, trades[-1].traded_price))
    # 查询当日所有的持仓
    print("query positions:")
    positions = xt_trader.query_stock_positions(acc)
    print("positions:", len(positions))
    if len(positions) != 0:
        print("last position:")
        print("{0} {1} {2}".format(positions[-1].account_id, positions[-1].stock_code, positions[-1].volume))
    # 根据股票代码查询对应持仓
    print("query position:")
    position = xt_trader.query_stock_position(acc, stock_code)
    if position:
        print("position:")
        print("{0} {1} {2}".format(position.account_id, position.stock_code, position.volume))
    # 阻塞线程，接收交易推送
    xt_trader.run_forever()

```

#### #进阶篇

##### #XtQuant运行逻辑

XtQuant封装了策略交易所需要的Python API接口，可以和MiniQMT客户端交互进行报单、撤单、查询资产、查询委托、查询成交、查询持仓以及收到资金、委托、成交和持仓等变动的主推消息。

##### #XtQuant数据字典

###### #交易市场(market)

###### #账号类型(account_type)

###### #委托类型(order_type)

股票

信用

期货六键风格

期货四键风格

期货两键风格

期货 - 跨商品套利

期货展期

股票期权

期货期权

ETF申赎

###### #报价类型(price_type)

提示

###### #委托状态(order_status)

| 枚举变量名 | 值 | 含义 |
| --- | --- | --- |
| xtconstant.ORDER_UNREPORTED | 48 | 未报 |
| xtconstant.ORDER_WAIT_REPORTING | 49 | 待报 |
| xtconstant.ORDER_REPORTED | 50 | 已报 |
| xtconstant.ORDER_REPORTED_CANCEL | 51 | 已报待撤 |
| xtconstant.ORDER_PARTSUCC_CANCEL | 52 | 部成待撤 |
| xtconstant.ORDER_PART_CANCEL | 53 | 部撤（已经有一部分成交，剩下的已经撤单） |
| xtconstant.ORDER_CANCELED | 54 | 已撤 |
| xtconstant.ORDER_PART_SUCC | 55 | 部成（已经有一部分成交，剩下的待成交） |
| xtconstant.ORDER_SUCCEEDED | 56 | 已成 |
| xtconstant.ORDER_JUNK | 57 | 废单 |
| xtconstant.ORDER_UNKNOWN | 255 | 未知 |

###### #账号状态(account_status)

| 枚举变量名 | 值 | 含义 |
| --- | --- | --- |
| xtconstant.ACCOUNT_STATUS_INVALID | -1 | 无效 |
| xtconstant.ACCOUNT_STATUS_OK | 0 | 正常 |
| xtconstant.ACCOUNT_STATUS_WAITING_LOGIN | 1 | 连接中 |
| xtconstant.ACCOUNT_STATUSING | 2 | 登陆中 |
| xtconstant.ACCOUNT_STATUS_FAIL | 3 | 失败 |
| xtconstant.ACCOUNT_STATUS_INITING | 4 | 初始化中 |
| xtconstant.ACCOUNT_STATUS_CORRECTING | 5 | 数据刷新校正中 |
| xtconstant.ACCOUNT_STATUS_CLOSED | 6 | 收盘后 |
| xtconstant.ACCOUNT_STATUS_ASSIS_FAIL | 7 | 穿透副链接断开 |
| xtconstant.ACCOUNT_STATUS_DISABLEBYSYS | 8 | 系统停用（总线使用-密码错误超限） |
| xtconstant.ACCOUNT_STATUS_DISABLEBYUSER | 9 | 用户停用（总线使用） |

###### #划拨方向(transfer_direction)

| 枚举变量名 | 值 | 含义 |
| --- | --- | --- |
| xtconstant.FUNDS_TRANSFER_NORMAL_TO_SPEED | 510 | 资金划拨-普通柜台到极速柜台 |
| xtconstant.FUNDS_TRANSFER_SPEED_TO_NORMAL | 511 | 资金划拨-极速柜台到普通柜台 |
| xtconstant.NODE_FUNDS_TRANSFER_SH_TO_SZ | 512 | 节点资金划拨-上海节点到深圳节点 |
| xtconstant.NODE_FUNDS_TRANSFER_SZ_TO_SH | 513 | 节点资金划拨-深圳节点到上海节点 |

###### #多空方向(direction)

| 枚举变量名 | 值 | 含义 |
| --- | --- | --- |
| xtconstant.DIRECTION_FLAG_LONG | 48 | 多 |
| xtconstant.DIRECTION_FLAG_SHORT | 49 | 空 |

###### #交易操作(offset_flag)

| 枚举变量名 | 值 | 含义 |
| --- | --- | --- |
| xtconstant.OFFSET_FLAG_OPEN | 48 | 买入，开仓 |
| xtconstant.OFFSET_FLAG_CLOSE | 49 | 卖出，平仓 |
| xtconstant.OFFSET_FLAG_FORCECLOSE | 50 | 强平 |
| xtconstant.OFFSET_FLAG_CLOSETODAY | 51 | 平今 |
| xtconstant.OFFSET_FLAG_ClOSEYESTERDAY | 52 | 平昨 |
| xtconstant.OFFSET_FLAG_FORCEOFF | 53 | 强减 |
| xtconstant.OFFSET_FLAG_LOCALFORCECLOSE | 54 | 本地强平 |

##### #XtQuant数据结构说明

###### #资产XtAsset

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| cash | float | 可用金额 |
| frozen_cash | float | 冻结金额 |
| market_value | float | 持仓市值 |
| total_asset | float | 总资产 |

###### #委托XtOrder

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| stock_code | str | 证券代码，例如"600000.SH" |
| order_id | int | 订单编号 |
| order_sysid | str | 柜台合同编号 |
| order_time | int | 报单时间 |
| order_type | int | 委托类型，参见数据字典在新窗口打开 |
| order_volume | int | 委托数量 |
| price_type | int | 报价类型，该字段在返回时为柜台返回类型，不等价于下单传入的price_type，枚举值不一样功能一样，参见数据字典在新窗口打开 |
| price | float | 委托价格 |
| traded_volume | int | 成交数量 |
| traded_price | float | 成交均价 |
| order_status | int | 委托状态，参见数据字典在新窗口打开 |
| status_msg | str | 委托状态描述，如废单原因 |
| strategy_name | str | 策略名称 |
| order_remark | str | 委托备注，最大 24 个英文字符 |
| direction | int | 多空方向，股票不适用；参见数据字典在新窗口打开 |
| offset_flag | int | 交易操作，用此字段区分股票买卖，期货开、平仓，期权买卖等；参见数据字典在新窗口打开 |

###### #成交XtTrade

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| stock_code | str | 证券代码 |
| order_type | int | 委托类型，参见数据字典在新窗口打开 |
| traded_id | str | 成交编号 |
| traded_time | int | 成交时间 |
| traded_price | float | 成交均价 |
| traded_volume | int | 成交数量 |
| traded_amount | float | 成交金额 |
| order_id | int | 订单编号 |
| order_sysid | str | 柜台合同编号 |
| strategy_name | str | 策略名称 |
| order_remark | str | 委托备注，最大 24 个英文字符( |
| direction | int | 多空方向，股票不适用；参见数据字典在新窗口打开 |
| offset_flag | int | 交易操作，用此字段区分股票买卖，期货开、平仓，期权买卖等；参见数据字典在新窗口打开 |

###### #持仓XtPosition

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| stock_code | str | 证券代码 |
| volume | int | 持仓数量 |
| can_use_volume | int | 可用数量 |
| open_price | float | 开仓价（返回与成本价一致） |
| market_value | float | 市值 |
| frozen_volume | int | 冻结数量 |
| on_road_volume | int | 在途股份 |
| yesterday_volume | int | 昨夜拥股 |
| avg_price | float | 成本价 |
| direction | int | 多空方向，股票不适用；参见数据字典在新窗口打开 |

###### #期货持仓统计XtPositionStatistics

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_id | string | 账户 |
| exchange_id | string | 市场代码 |
| exchange_name | string | 市场名称 |
| product_id | string | 品种代码 |
| instrument_id | string | 合约代码 |
| instrument_name | string | 合约名称 |
| direction | int | 多空方向，股票不适用；参见数据字典在新窗口打开 |
| hedge_flag | int | 投保类型；参见投保类型在新窗口打开 |
| position | int | 持仓数量 |
| yesterday_position | int | 昨仓数量 |
| today_position | int | 今仓数量 |
| can_close_vol | int | 可平数量 |
| position_cost | float | 持仓成本 |
| avg_price | float | 持仓均价 |
| position_profit | float | 持仓盈亏 |
| float_profit | float | 浮动盈亏 |
| open_price | float | 开仓均价 |
| open_cost | float | 开仓成本 |
| used_margin | float | 已使用保证金 |
| used_commission | float | 已使用的手续费 |
| frozen_margin | float | 冻结保证金 |
| frozen_commission | float | 冻结手续费 |
| instrument_value | float | 市值，合约价值 |
| open_times | int | 开仓次数 |
| open_volume | int | 总开仓量 中间平仓不减 |
| cancel_times | int | 撤单次数 |
| last_price | float | 最新价 |
| rise_ratio | float | 当日涨幅 |
| product_name | string | 产品名称 |
| royalty | float | 权利金市值 |
| expire_date | string | 到期日 |
| assest_weight | float | 资产占比 |
| increase_by_settlement | float | 当日涨幅（结） |
| margin_ratio | float | 保证金占比 |
| float_profit_divide_by_used_margin | float | 浮盈比例（保证金） |
| float_profit_divide_by_balance | float | 浮盈比例（动态权益） |
| today_profit_loss | float | 当日盈亏（结） |
| yesterday_init_position | int | 昨日持仓 |
| frozen_royalty | float | 冻结权利金 |
| today_close_profit_loss | float | 当日盈亏（收） |
| close_profit | float | 平仓盈亏 |
| ft_product_name | string | 品种名称 |

###### #异步下单委托反馈XtOrderResponse

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| order_id | int | 订单编号 |
| strategy_name | str | 策略名称 |
| order_remark | str | 委托备注 |
| seq | int | 异步下单的请求序号 |

###### #异步撤单委托反馈XtCancelOrderResponse

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| order_id | int | 订单编号 |
| order_sysid | str | 柜台委托编号 |
| cancel_result | int | 撤单结果（0 成功，-1 失败） |
| seq | int | 异步撤单的请求序号 |

###### #下单失败错误XtOrderError

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| order_id | int | 订单编号 |
| error_id | int | 下单失败错误码 |
| error_msg | str | 下单失败具体信息 |
| strategy_name | str | 策略名称 |
| order_remark | str | 委托备注 |

###### #撤单失败错误XtCancelError

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| order_id | int | 订单编号 |
| market | int | 交易市场 0:上海 1:深圳 |
| order_sysid | str | 柜台委托编号 |
| error_id | int | 下单失败错误码 |
| error_msg | str | 下单失败具体信息 |

###### #信用账号资产XtCreditDetail

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| m_nStatus | int | 账号状态 |
| m_nUpdateTime | int | 更新时间 |
| m_nCalcConfig | int | 计算参数 |
| m_dFrozenCash | float | 冻结金额 |
| m_dBalance | float | 总资产 |
| m_dAvailable | float | 可用金额 |
| m_dPositionProfit | float | 持仓盈亏 |
| m_dMarketValue | float | 总市值 |
| m_dFetchBalance | float | 可取金额 |
| m_dStockValue | float | 股票市值 |
| m_dFundValue | float | 基金市值 |
| m_dTotalDebt | float | 总负债 |
| m_dEnableBailBalance | float | 可用保证金 |
| m_dPerAssurescaleValue | float | 维持担保比例 |
| m_dAssureAsset | float | 净资产 |
| m_dFinDebt | float | 融资负债 |
| m_dFinDealAvl | float | 融资本金 |
| m_dFinFee | float | 融资息费 |
| m_dSloDebt | float | 融券负债 |
| m_dSloMarketValue | float | 融券市值 |
| m_dSloFee | float | 融券息费 |
| m_dOtherFare | float | 其它费用 |
| m_dFinMaxQuota | float | 融资授信额度 |
| m_dFinEnableQuota | float | 融资可用额度 |
| m_dFinUsedQuota | float | 融资冻结额度 |
| m_dSloMaxQuota | float | 融券授信额度 |
| m_dSloEnableQuota | float | 融券可用额度 |
| m_dSloUsedQuota | float | 融券冻结额度 |
| m_dSloSellBalance | float | 融券卖出资金 |
| m_dUsedSloSellBalance | float | 已用融券卖出资金 |
| m_dSurplusSloSellBalance | float | 剩余融券卖出资金 |

###### #负债合约StkCompacts

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| compact_type | int | 合约类型 |
| cashgroup_prop | int | 头寸来源 |
| exchange_id | int | 证券市场 |
| open_date | int | 开仓日期 |
| business_vol | int | 合约证券数量 |
| real_compact_vol | int | 未还合约数量 |
| ret_end_date | int | 到期日 |
| business_balance | float | 合约金额 |
| businessFare | float | 合约息费 |
| real_compact_balance | float | 未还合约金额 |
| real_compact_fare | float | 未还合约息费 |
| repaid_fare | float | 已还息费 |
| repaid_balance | float | 已还金额 |
| instrument_id | str | 证券代码 |
| compact_id | str | 合约编号 |
| position_str | str | 定位串 |

###### #融资融券标的CreditSubjects

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| slo_status | int | 融券状态 |
| fin_status | int | 融资状态 |
| exchange_id | int | 证券市场 |
| slo_ratio | float | 融券保证金比例 |
| fin_ratio | float | 融资保证金比例 |
| instrument_id | str | 证券代码 |

###### #可融券数据CreditSloCode

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| cashgroup_prop | int | 头寸来源 |
| exchange_id | int | 证券市场 |
| enable_amount | int | 融券可融数量 |
| instrument_id | str | 证券代码 |

###### #标的担保品CreditAssure

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| assure_status | int | 是否可做担保 |
| exchange_id | int | 证券市场 |
| assure_ratio | float | 担保品折算比例 |
| instrument_id | str | 证券代码 |

###### #账号状态XtAccountStatus

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| status | int | 账号状态，参见数据字典在新窗口打开 |

###### #账号信息XtAccountInfo

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| account_type | int | 账号类型，参见数据字典在新窗口打开 |
| account_id | str | 资金账号 |
| broker_type | int | 同 account_type |
| platform_id | int | 平台号 |
| account_classification | int | 账号分类 |
| login_status | int | 账号状态，参见数据字典在新窗口打开 |

###### #约券相关异步接口的反馈XtSmtAppointmentResponse

| 属性 | 类型 | 注释 |
| --- | --- | --- |
| seq | int | 异步请求序号 |
| success | bool | 申请是否成功 |
| msg | str | 反馈信息 |
| apply_id | str | 若申请成功返回资券申请编号，否则返回-1 |

##### #XtQuant API说明

###### #系统设置接口

#### #创建API实例

```python
XtQuantTrader(path, session_id)

```

```python
path = 'D:\\迅投极速交易终端 睿智融科版\\userdata_mini'
#### session_id为会话编号，策略使用方对于不同的Python策略需要使用不同的会话编号
session_id = 123456
#后续的所有示例将使用该实例对象
xt_trader = XtQuantTrader(path, session_id)

```

#### #注册回调类

```python
register_callback(callback)

```

```python
#### 创建交易回调类对象，并声明接收回调
class MyXtQuantTraderCallback(XtQuantTraderCallback)：
	...
	pass
callback = MyXtQuantTraderCallback()
#xt_trader为XtQuant API实例对象
xt_trader.register_callback(callback)

```

#### #准备API环境

```python
start()

```

```python
#### 启动交易线程
#xt_trader为XtQuant API实例对象
xt_trader.start()

```

#### #创建连接

```python
connect()

```

```python
#### 建立交易连接，返回0表示连接成功
#xt_trader为XtQuant API实例对象
connect_result = xt_trader.connect()
print(connect_result)

```

#### #停止运行

```python
stop()

```

```python
#xt_trader为XtQuant API实例对象
xt_trader.stop()

```

#### #阻塞当前线程进入等待状态

```python
run_forever()

```

```python
#xt_trader为XtQuant API实例对象
xt_trader.run_forever()

```

#### #开启主动请求接口的专用线程

```python
set_relaxed_response_order_enabled(enabled)

```

释义

参数

返回

备注

如果开启，在on_stock_order等推送回调中调用同步请求不会卡住，但查询和推送的数据在时序上会变得不确定

```python
timeline	t1	t2	t3	t4
callback	push1	push2	push3	resp4
do		query4 ------------------^

```

例如：分别在t1 t2 t3时刻到达三条委托数据，在on_push1中调用同步委托查询接口query_orders()

未开启宽松时序时，查询返回resp4会在t4时刻排队到push3完成之后处理，这使得同步等待结果的查询不能返回而卡住执行

开启宽松时序时，查询返回的resp4由专用线程返回，程序正常执行，但此时查到的resp4是push3之后的状态，也就是说resp4中的委托要比push2 push3这两个前一时刻推送的数据新，但在更早的t1时刻就进入了处理

使用中请根据策略实际情况来开启，通常情况下，推荐在on_stock_order等推送回调中使用查询接口的异步版本，如query_stock_orders_async

###### #操作接口

#### #订阅账号信息

```python
subscribe(account)

```

```python
account = StockAccount('1000000365')
#xt_trader为XtQuant API实例对象
subscribe_result = xt_trader.subscribe(account)

```

#### #反订阅账号信息

```python
unsubscribe(account)

```

```python
account = StockAccount('1000000365')
#xt_trader为XtQuant API实例对象
unsubscribe_result = xt_trader.unsubscribe(account)

```

#### #股票同步报单

```python
order_stock(account, stock_code, order_type, order_volume, price_type, price, strategy_name, order_remark)

```

```python
account = StockAccount('1000000365')
#xt_trader为XtQuant API实例对象
order_id = xt_trader.order_stock(account, '600000.SH', xtconstant.STOCK_BUY, 1000, xtconstant.FIX_PRICE, 10.5, 'strategy1', 'order_test')

```

#### #股票异步报单

```python
order_stock_async(account, stock_code, order_type, order_volume, price_type, price, strategy_name, order_remark)

```

```python
account = StockAccount('1000000365')
#xt_trader为XtQuant API实例对象
seq = xt_trader.order_stock_async(account, '600000.SH', xtconstant.STOCK_BUY, 1000, xtconstant.FIX_PRICE, 10.5, 'strategy1', 'order_test')

```

#### #股票同步撤单

```python
cancel_order_stock(account, order_id)

```

```python
account = StockAccount('1000000365')
order_id = 100
#xt_trader为XtQuant API实例对象
cancel_result = xt_trader.cancel_order_stock(account, order_id)

```

#### #股票同步撤单

```python
cancel_order_stock_sysid(account, market, order_sysid)

```

```python
account = StockAccount('1000000365')
market = xtconstant.SH_MARKET
order_sysid = "100" 
#xt_trader为XtQuant API实例对象
cancel_result = xt_trader.cancel_order_stock_sysid(account, market, order_sysid)

```

#### #股票异步撤单

```python
cancel_order_stock_async(account, order_id)

```

```python
account = StockAccount('1000000365')
order_id = 100
#xt_trader为XtQuant API实例对象
cancel_result = xt_trader.cancel_order_stock_async(account, order_id)

```

#### #股票异步撤单

```python
cancel_order_stock_sysid_async(account, market, order_sysid)

```

```python
account = StockAccount('1000000365')
market = xtconstant.SH_MARKET
order_sysid = "100" 
#xt_trader为XtQuant API实例对象
cancel_result = xt_trader.cancel_order_stock_sysid_async(account, market, order_sysid)

```

#### #资金划拨

```python
fund_transfer(account, transfer_direction, price)

```

#### #外部交易数据录入

```python
sync_transaction_from_external(operation, data_type, account, deal_list)

```

释义

参数

返回

示例

```python
deal_list = [
    			{'m_strExchangeID':'SF', 'm_strInstrumentID':'ag2407'
        		, 'm_strTradeID':'123456', 'm_strOrderSysID':'1234566'
        		, 'm_dPrice':7600, 'm_nVolume':1
        		, 'm_strTradeDate': '20240627'
            	}
]
resp = xt_trader.sync_transaction_from_external('ADD', 'DEAL', acc, deal_list)
print(resp)
#成功输出示例：{'msg': 'sync transaction from external success'}
#失败输出示例：{'error': {'msg': '[0-0: invalid operation type: ADDD], '}}

```

###### #股票查询接口

#### #资产查询

```python
query_stock_asset(account)

```

```python
account = StockAccount('1000000365')
#xt_trader为XtQuant API实例对象
asset = xt_trader.query_stock_asset(account)

```

#### #委托查询

```python
query_stock_orders(account, cancelable_only = False)

```

```python
account = StockAccount('1000000365')
#xt_trader为XtQuant API实例对象
orders = xt_trader.query_stock_orders(account, False)

```

#### #成交查询

```python
query_stock_trades(account)

```

```python
account = StockAccount('1000000365')
#xt_trader为XtQuant API实例对象
trades = xt_trader.query_stock_trades(account)

```

#### #持仓查询

```python
query_stock_positions(account)

```

```python
account = StockAccount('1000000365')
#xt_trader为XtQuant API实例对象
positions = xt_trader.query_stock_positions(account)

```

#### #期货持仓统计查询

```python
query_position_statistics(account)

```

```python
account = StockAccount('1000000365', 'FUTURE')
#xt_trader为XtQuant API实例对象
positions = xt_trader.query_position_statistics(account)

```

###### #信用查询接口

#### #信用资产查询

```python
query_credit_detail(account)

```

```python
account = StockAccount('1208970161', 'CREDIT')
#xt_trader为XtQuant API实例对象
datas = xt_trader.query_credit_detail(account)

```

#### #负债合约查询

```python
query_stk_compacts(account)

```

```python
account = StockAccount('1208970161', 'CREDIT')
#xt_trader为XtQuant API实例对象
datas = xt_trader.query_stk_compacts(account)

```

#### #融资融券标的查询

```python
query_credit_subjects(account)

```

```python
account = StockAccount('1208970161', 'CREDIT')
#xt_trader为XtQuant API实例对象
datas = xt_trader.query_credit_subjects(account)

```

#### #可融券数据查询

```python
query_credit_slo_code(account)

```

```python
account = StockAccount('1208970161', 'CREDIT')
#xt_trader为XtQuant API实例对象
datas = xt_trader.query_credit_slo_code(account)

```

#### #标的担保品查询

```python
query_credit_assure(account)

```

```python
account = StockAccount('1208970161', 'CREDIT')
#xt_trader为XtQuant API实例对象
datas = xt_trader.query_credit_assure(account)

```

###### #其他查询接口

#### #新股申购额度查询

```python
query_new_purchase_limit(account)

```

#### #当日新股信息查询

```python
query_ipo_data()

```

释义

参数

返回

dict 新股新债信息数据集

{ stock1: info1, stock2: info2, ... }

返回值示例

```python
{'754810.SH': {'name': '丰山发债', 'type': 'BOND', 'maxPurchaseNum': 10000, 'minPurchaseNum': 10, 'purchaseDate': '20220627', 'issuePrice': 100.0}, '301208.SZ': {'name': '中亦科技', 'type': 'STOCK', 'maxPurchaseNum': 16500, 'minPurchaseNum': 500, 'purchaseDate': '20220627', 'issuePrice': 46.06}}

```

备注

#### #账号信息查询

```python
query_account_infos()

```

释义

参数

返回

list 账号信息列表

备注

#### #账号状态查询

```python
query_account_status()

```

释义

参数

返回

list 账号状态列表

备注

#### #普通柜台资金查询

```python
query_com_fund(account)

```

#### #普通柜台持仓查询

```python
query_com_position(account)

```

#### #通用数据导出

```python
export_data(account, result_path, data_type, start_time = None, end_time = None, user_param = {})

```

释义

参数

返回

示例

```python
resp = xt_trader.export_data(acc, 'C:\\Users\\Desktop\\test\\deal.csv', 'deal')
print(resp)
#成功输出示例：{'msg': 'export success'}
#失败输出示例：{'error': {'errorMsg': 'can not find account info, accountID:2000449 accountType:2'}}

```

#### #通用数据查询

```python
query_data(account, result_path, data_type, start_time = None, end_time = None, user_param = {})

```

释义

参数

同export_data

返回

示例

```python
data = xt_trader.query_data(acc, 'C:\\Users\\Desktop\\test\\deal.csv', 'deal')
print(data)
#成功输出示例：
####    account_id    account_Type    stock_code    order_type    ...  
#0    2003695    2    688488.SH    23    ...
#1    2003695    2    000096.SZ    23    ...
#失败输出示例：{'error': {'errorMsg': 'can not find account info, accountID:2000449 accountType:2'}}

```

###### #约券相关接口

#### #券源行情查询

```python
smt_query_quoter(account)

```

#### #库存券约券申请

```python
smt_negotiate_order_async(self, account, src_group_id, order_code, date, amount, apply_rate, dict_param={})

```

释义

参数

注：目前有如下参数通过一个可缺省的字典传递，键名与参数名称相同

返回

示例

```python
account = StockAccount('1000008', 'CREDIT')
dict_param = {'subFareRate':0.1, 'fineRate':0.1}
#xt_trader为XtQuant API实例对象
seq = xt_trader.smt_negotiate_order_async(account, '', '000001.SZ', 7, 100, 0.2, dict_param)

```

#### #约券合约查询

```python
smt_query_compact(account)

```

###### #回调类

```python
class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_disconnected(self):
        """
        连接状态回调
        :return:
        """
        print("connection lost")
    def on_account_status(self, status):
        """
        账号状态信息推送
        :param response: XtAccountStatus 对象
        :return:
        """
        print("on_account_status")
        print(status.account_id, status.account_type, status.status)
    def on_stock_order(self, order):
        """
        委托信息推送
        :param order: XtOrder对象
        :return:
        """
        print("on order callback:")
        print(order.stock_code, order.order_status, order.order_sysid)
    def on_stock_trade(self, trade):
        """
        成交信息推送
        :param trade: XtTrade对象
        :return:
        """
        print("on trade callback")
        print(trade.account_id, trade.stock_code, trade.order_id)
    def on_order_error(self, order_error):
        """
        下单失败信息推送
        :param order_error:XtOrderError 对象
        :return:
        """
        print("on order_error callback")
        print(order_error.order_id, order_error.error_id, order_error.error_msg)
    def on_cancel_error(self, cancel_error):
        """
        撤单失败信息推送
        :param cancel_error: XtCancelError 对象
        :return:
        """
        print("on cancel_error callback")
        print(cancel_error.order_id, cancel_error.error_id, cancel_error.error_msg)
    def on_order_stock_async_response(self, response):
        """
        异步下单回报推送
        :param response: XtOrderResponse 对象
        :return:
        """
        print("on_order_stock_async_response")
        print(response.account_id, response.order_id, response.seq)
    def on_smt_appointment_async_response(self, response):
        """
        :param response: XtAppointmentResponse 对象
        :return:
        """
        print("on_smt_appointment_async_response")
        print(response.account_id, response.order_sysid, response.error_id, response.error_msg, response.seq)

```

#### #连接状态回调

```python
on_disconnected()

```

#### #账号状态信息推送

```python
on_account_status(data)

```

#### #委托信息推送

```python
on_stock_order(data)

```

#### #成交信息推送

```python
on_stock_trade(data)

```

#### #下单失败信息推送

```python
on_order_error(data)

```

#### #撤单失败信息推送

```python
on_cancel_error(data)

```

#### #异步下单回报推送

```python
on_order_stock_async_response(data)

```

#### #约券相关异步接口的回报推送

```python
on_smt_appointment_async_response(data)

```



---

### download_xtquant.html

**来源**: [https://dict.thinktrader.net/nativeApi/download_xtquant.html](https://dict.thinktrader.net/nativeApi/download_xtquant.html)



| 更新日期 | 版本 | 下载 | 更新说明 |
| --- | --- | --- | --- |
| 20251219 | xtquant_250807 | 点击下载 | token模式，K线全推和全推数据加载模式调整从xtdc.init()后立刻加载，调整为在第一次使用数据时加载xttrader支持智能算法获取智能算法参数配置信息接口get_smart_algo_param智能算法下单接口smart_algo_order_async智能算法任务查询接口query_smart_algo_task智能算法任务撤销接口cancel_smart_algo_task_async获取当前连接订阅的数据信息xtdata.get_current_connect_sub_info（需要投研版本）获取客户端所有订阅信息xtdata.get_all_sub_info()（需要投研版本）获取委托在千档队列中的排名xtdata.get_order_rank() （需要投研版本）token模式可以设置千档数据源模式xtdc.set_thousand_source_mode()token模式同datadir只允许启动一个xtdc进程get_tabular_data参数不合法返回None大单统计字段调整，查阅xtdata.md文档vix市场的订阅和全推支持显示夜盘真实时间BugFix: 修复期货0点前夜盘复权不生效的问题 |
| 20250516 | xtquant_250516 | 点击下载压缩包目录结构已调整到和之前一致，带有xtquant文件夹 | 支持python3.13版本xttrader 支持银证转账银行信息查询 xttrader.query_bank_info()银行账户余额查询xttrader.query_bank_amount()银证转账转入 xttrader.bank_transfer_in()银证转账转出 xttrader.bank_transfer_out()银行卡流水记录查询xttrader.query_bank_transfer_stream()xttrader 支持期货和期权资金划转权资金转期货 xttrader.ctp_transfer_option_to_future()期货资金转期权 xttrader.ctp_transfer_future_to_option()xttrader支持北交所xtconstant 添加北交所市价报价方式说明xttrader 交易数据字段调整委托 XtOrder 新增股东代码 secu_account证券名称 instrument_name成交 XtTrade 新增股东代码 secu_account证券名称 instrument_name持仓 XtPosition 新增股东代码 secu_account证券名称 instrument_name当前价 last_price盈亏比例 profit_rate浮动盈亏 float_profit持仓盈亏 position_profit开仓日期 open_date（只对期货可用）账号资金 XtAsset 新增可取余额 fetch_balance当前余额 current_balance（当前余额 = 可用资金 + 冻结资金）xtdata获取数据函数支持以datetime形式传入时间范围合约信息添加交易日字段 TradingDayxtdata.get_instrument_detail()支持获取大单统计数据（需要vip权限）xtdata.get_transactioncount()支持获取带有分类信息的板块列表（需要投研版本）xtdata.get_sector_info()期权合约信息添加期权预估保证金 OptEstimatedMargin（需要投研版本）xtdata.get_option_detail_data()郑商所期货、期权品种提供标准化代码的字段（如 MA2504.ZF）（需要投研版本）xtdata获取数据函数支持ATM市场xtdata.get_market_data()xtdata.get_market_data_ex()BugFix: 订阅数据问题 |
| 20241017 | xtquant_241014 | 点击下载 | xtdata.get_option_detail_data()期权多空方向类型判断调整xtdata.get_trading_calendar() 自动下载所需的节假日数据xtdata.get_instrument_detail() 字段ExpireDate类型由int调整为strtick数据增加现手字段(tickvol)，即当前tick累计成交量与上条数据的差值新增函数xtdata.get_formula_result()，用于获取subscribe_formula()的模型结果修复token模式下启用K线全推后单支订阅数据周期错误的问题 |
| 20240926 | xtquant_240920a | 有已知缺陷，暂不提供下载在token模式下，启用K线全推后单支订阅数据周期错误 | 修复xtdata.subscribe_quote()返回订阅号为None的问题 |
| 20240923 | xtquant_240920 | 有已知缺陷，暂不提供下载 | token模式，可以设置初始化的市场列表xtdatacenter.set_init_markets()函数xtdata.get_period_list() 结果结构调整添加函数 xtdata.get_trading_contract_list()获取当前主力合约可交易标的列表添加用于获取交易时段的系列函数xtdata.get_trading_period()xtdata.get_all_trading_periods()xtdata.get_all_kline_trading_periods()添加函数 xtdata.subscribe_quote2()支持复权方式参数 |
| 20240822 | xtquant_240812 | 点击下载 | 期货夜盘显示真实时间功能默认开启未开启时， 周六凌晨的行情数据时间为周一开启时，周六凌晨的行情数据时间为周六新增板块：过期上交所、过期深交所沪港通深港通板块不再显示历史标的撤单接口的市场参数支持字符串格式，如SH、SFxttrader.cancel_order_stock_sysid()和xttrader.cancel_order_stock_sysid_async()添加函数xtdata.get_his_option_list_batch()和xtdata.get_his_option_list()获取历史上某段时间的指定品种期权信息列表依赖数据'optionhistorycontract'期权函数支持商品期权品种 xtdata.get_option_undl_data()和xtdata.get_option_list()郑商所期权标的代码调整为4位 xtdata.get_option_detail_data()移除郑商所过滤重复tick的逻辑 |
| 20240617 | xtquant_240613 | 点击下载 | 支持python3.12版本xtdata支持选择端口范围，在范围内自动连接添加函数xtdata.get_full_kline() 批量获取当日K线数据（需要开启K线全推）支持获取新闻公告数据xtdata.get_market_data()系列函数 数据周期：announcement支持获取涨跌停连板数据xtdata.get_market_data()系列函数 数据周期：limitupperformance支持获取港股通持股明细数据xtdata.get_market_data()系列函数 数据周期：hktdetails,hktstatistics支持获取外盘的行情数据（需购买相应服务）行情订阅xtdata.subscribe_quote()和行情获取xtdata.get_market_data()系列函数，支持美股品种的获取支持订阅vba模型（连接投研端）xtdata.subscribe_formula()token模式下初始化全推市场可选xtdatacenter.set_wholequote_market_list()token模式下行情连接优选机制调整xtdatacenter.set_allow_optmize_address()会使用第一个地址作为全推连接token模式下期货周末夜盘数据时间模式可选,可以选择展示为周一凌晨时间或真实的周六凌晨时间xtdatacenter.set_future_realtime_mode() |
| 20240329 | xtquant_240329 | 点击下载 | 郑商所期货品种支持使用4位年月代码（例如：CF2303.ZF）xtdata.get_instrument_detail()支持使用4位年月代码获取历史主力合约数据 新增4位年月代码字段支持获取etf的iopv数据分笔数据添加iopv字段（pe）xtdata.get_market_data()系列函数 数据周期：etfiopv1m（分钟级） etfiopv1d（日级）期权函数xtdata.get_option_detail_data() 新增标的品种代码字段 OptUndlCodeFull新增板块 上证转债、沪深转债、T+0基金连接状态监听接口回调数据结构调整xtdata.watch_quote_server_status()xtdata.watch_xtquant_status()新增接口 xtdata.subscribe_formula() 支持连接投研端调用vbatoken模式下支持按用户权限放开并行接入数量本地python回测支持多线程优化7*24连续交易的问题 |
| 20240205 | xtquant_240119b | 点击下载 | 修复token模式下偶发的订阅数据异常问题有问题的版本：240119, 240119atoken模式下并行接入数量放宽至10个 |
| 20240129 | xtquant_240119a | 点击下载 | 合约信息接口支持参数控制获取全部字段xtdata.get_instrument_detail(iscomplete = True)并添加以下字段期货和期权手续费方式(ChargeType)开仓手续费(率)(ChargeOpen)平仓手续费(率)(ChargeClose)开今仓(日内开仓)手续费(率)(ChargeTodayOpen)平今仓(日内平仓)手续费(率)(ChargeTodayClose)交割月持仓倍数(OpenInterestMultiple)添加客户端连接状态监听接口 xtdata.watch_xtquant_status()支持获取退市可转债数据xtdata.get_market_data()系列函数 数据周期：delistchangebond支持获取待发可转债数据xtdata.get_market_data()系列函数 数据周期：replacechangebond优化K线全推的断线重连逻辑 |
| 20240119 | xtquant_240119 | 点击下载 | xtdata.subscribe_quote()和xtdata.get_market_data()系列函数，添加新的K线数据周期新周期包含：周线(1w)、月线(1mon)、季度线(1q)、半年线(1hy)、年线(1y)支持获取千档委买委卖队列数据订阅函数 xtdata.subscribe_l2thousand_queue()获取函数 xtdata.get_l2thousand_queue()支持港股lv2数据（待后续迅投lv2数据源上线后可用）支持获取港股席位数据订阅函数 xtdata.subscribe_quote(period = 'brokerqueue')获取函数 xtdata.get_broker_queue_data()xtdata.get_full_tick()在VIP模式下提供成交笔数字段（transactionNum）xtdata.get_option_detail_data()支持获取商品期权数据支持获取历史主力合约数据xtdata.get_market_data()系列函数 数据周期：historymaincontract修复 获取上证期权、深证期权tick行情数据价格精度错误的问题修复 期货夜盘分钟线获取不到的问题优化下载数据流程支持设置行情源自动连接目标地址范围xtdatacenter.set_allow_optmize_address()xtdata.get_local_data()支持指定数据路径 |
| 20231228 | xtquant_231209a | 点击下载 | 修复xtdata.get_trading_calendar()获取历史范围返回数据重复的问题添加xtdata.get_trading_calendar()目前仅支持SH,SZ市场的说明（其他市场交易日历陆续对接中）添加快照指标数据周期 'snapshotindex'（包含量比、涨速、换手等字段）修复板块指数（BKZS）分钟线获取不到的问题添加xtdatacenter中的北交所、沪深京A股板块修复xtdata.subscribe_whole_quote()订阅全推数据中的pvolume字段单位错误（股票、转债的pvolume单位为股，所有品种volume单位均为手，其余品种情况详见网页文档） |
| 20231209 | xtquant_231209 | 点击下载 | 添加ETF申赎清单信息相关接口下载数据 xtdata.download_etf_info()获取数据 xtdata.get_etf_info()添加节假日下载的接口 download_holiday_data（获取交易日历依赖节假日）添加涨跌停数据，数据周期'stoppricedata'添加连接成功时连接状态日志添加财务数据文档中十大股东、股东数的字段说明修复历史st数据获取失败的问题修复xtdatacenter提供数据时，和接收进程运行目录不同出现获取失败的问题优化模块退出时的表现移除xtdata.get_industry()接口 |
| 20231124 | xtquant_231101c | 点击下载 | 修复xtdata.get_market_data()系列的内存泄漏问题xtdatacenter.init()在重要市场初始化失败时抛出异常信息全推数据在第一次使用时订阅，减少不必要的带宽占用修复xtdatacenter退出时崩溃的问题修复同目录下xtdatacenter重复启动卡住的问题补全期货全推的月份连续合约（例如 ag01.SF）和交易合约（例如 ag2401.SF）日志相关优化 |
| 20231110 | xtquant_231101b | 点击下载 | 修复过期合约板块成分为空的问题优化xtdatatcenter监听端口后连接接入的时序xtdata.download_history_data添加增量下载参数，支持指定起始时间的增量下载修复token无效时调用接口崩溃的问题 |
| 20231106 | xtquant_231101a | 点击下载 | 修复退出时发生异常的问题优化初始化过程中行情连接和数据订阅的时序 |
| 20231101 | xtquant_231101 | 点击下载 | 添加xtdatacenter，支持以token方式登录行情服务添加xtdata.QuoteServer，支持通过xtdata控制、监控行情连接补充xtdata中对转债交易场景、ETF交易场景的数据支持调整了一些底层数据交互的实现方式完善xttrader期货交易场景下的开平仓方向字段 |
| 20230920 | xtquant_230825b | 点击下载 | 对应当前QMT券商版公版的下载python库券商版会有版本升级跟不上的情况，通常请使用这个公版版本以保证兼容性 |
| 20230905 | xtquant_230825a | 点击下载 | - |
| 20230825 | xtquant_230825 | 点击下载 | - |
| 20230301 | xtquant_230301 | 点击下载 | - |
| 20220817 | xtquant_220817 | 点击下载 | - |



---

### #XtQuant.XtData 行情模块

**来源**: [https://dict.thinktrader.net/nativeApi/xtdata.html](https://dict.thinktrader.net/nativeApi/xtdata.html)



#### #XtQuant.XtData 行情模块

xtdata是xtquant库中提供行情相关数据的模块，本模块旨在提供精简直接的数据满足量化交易者的数据需求，作为python库的形式可以被灵活添加到各种策略脚本中。

主要提供行情数据（历史和实时的K线和分笔）、财务数据、合约基础信息、板块和行业分类信息等通用的行情数据。

##### #版本信息

##### #接口概述

###### #运行逻辑

xtdata提供和MiniQmt的交互接口，本质是和MiniQmt建立连接，由MiniQmt处理行情数据请求，再把结果回传返回到python层。使用的行情服务器以及能获取到的行情数据和MiniQmt是一致的，要检查数据或者切换连接时直接操作MiniQmt即可。

对于数据获取接口，使用时需要先确保MiniQmt已有所需要的数据，如果不足可以通过补充数据接口补充，再调用数据获取接口获取。

对于订阅接口，直接设置数据回调，数据到来时会由回调返回。订阅接收到的数据一般会保存下来，同种数据不需要再单独补充。

###### #接口分类

###### #常用类型说明

###### #请求限制

##### #接口说明

###### #行情接口

#### #订阅单股行情

```python
subscribe_quote(stock_code, period='1d', start_time='', end_time='', count=0, callback=None)

```

释义

参数

stock_code - string 合约代码

period - string 周期

start_time - string 起始时间

end_time - string 结束时间

count - int 数据个数

callback - 数据推送回调

```python
def on_data(datas):
    for stock_code in datas:
        	print(stock_code, datas[stock_code])

```

返回

备注

#### #订阅全推行情

```python
subscribe_whole_quote(code_list, callback=None)

```

释义

参数

code_list - 代码列表，支持传入市场代码或合约代码两种方式

callback - 数据推送回调

```python
def on_data(datas):
    for stock_code in datas:
        	print(stock_code, datas[stock_code])

```

返回

备注

#### #反订阅行情数据

```python
unsubscribe_quote(seq)

```

#### #阻塞线程接收行情回调

```python
run()

```

#### #订阅模型

```python
subscribe_formula(formula_name, stock_code, period, start_time = '', end_time = '', count = -1, dividend_type = None, extend_param = {}, callback = None)

```

formula_name:str,模型名

stock_code:str,模型主图代码形式如'stkcode.market',如'000300.SH'；

period:str,K线周期类型 可选范围： 'tick':分笔线 '1d':日线 '1m':分钟线 '3m':三分钟线 '5m':5分钟线 '15m':15分钟线 '30m':30分钟线 '1h':小时线 '1w':周线 '1mon':月线 '1q':季线 '1hy':半年线 '1y':年线

start_time:str,模型运行起始时间,形如:'20200101';默认为空视为最早

end_time:str,模型运截止时间,形如:'20200101';默认为空视为最新

count:int,模型运行范围为向前count根bar,默认为-1运行所有bar

dividend_type:str,复权方式,默认为主图除权方式,可选范围： 'none':不复权 'front':向前复权 'back':向后复权 'front_ratio':等比向前复权 'back_ratio':等比向后复权

extend_param:dict,模型的入参,{参数名:参数值},形如{'a':1,'__basket':{}};

__basket:dict,可选参数,组合模型的股票池权重,形如{'600000.SH':0.06,'000001.SZ':0.01}

#### #反订阅模型

```python
unsubscribe_formula(subID)

```

#### #调用模型

```python
call_formula(formula_name,stock_code,period,start_time="",end_time="",count=-1,dividend_type="none",extend_param={})

```

释义

参数：

返回

#### #批量调用模型

```python
call_formula_batch(formula_names,stock_codes,period,start_time="",end_time="",count=-1,dividend_type="none",extend_params=[])

```

释义

参数：

返回

#### #生成因子数据

```python
generate_index_data(formula_name, formula_param = {}, stock_list = [], period = '1d', dividend_type = 'none', start_time = '', end_time = '', fill_mode = 'fixed', fill_value = float('nan'), result_path = None)

```

释义

参数

返回 None

备注 必须连接投研端使用，传入的formula_name需要存在于投研端中

#### #获取行情数据

```python
get_market_data(field_list=[], stock_list=[], period='1d', start_time='', end_time='', count=-1, dividend_type='none', fill_data=True)

```

#### #获取本地行情数据

```python
get_local_data(field_list=[], stock_list=[], period='1d', start_time='', end_time='', count=-1,
               dividend_type='none', fill_data=True, data_dir=data_dir)

```

#### #获取全推数据

```python
get_full_tick(code_list)

```

#### #获取除权数据

```python
get_divid_factors(stock_code, start_time='', end_time='')

```

#### #下载历史行情数据

```python
download_history_data(stock_code, period, start_time='', end_time='', incrementally = None)

```

```python
download_history_data2(stock_list, period, start_time='', end_time='', callback=None,incrementally = None)

```

释义

参数

stock_list - list 合约列表

period - string 周期

start_time - string 起始时间

end_time - string 结束时间

callback - func 回调函数

参数为进度信息dict

```python
def on_progress(data):
	print(data)
	# {'finished': 1, 'total': 50, 'stockcode': '000001.SZ', 'message': ''}

```

返回

备注

#### #下载过期（退市）合约信息

```python
download_history_contracts()

```

#### #获取节假日数据

```python
get_holidays()

```

#### #获取交易日历

```python
get_trading_calendar(market, start_time = '', end_time = '')

```

#### #可转债基础信息的下载

```python
download_cb_data()

```

#### #获取可转债基础信息

```python
get_cb_info(stockcode)

```

#### #获取新股申购信息

```python
get_ipo_info(start_time, end_time)

```

释义

参数

返回

list[dict]，新股申购信息

```python
securityCode - string 证券代码
codeName - string 代码简称
market - string 所属市场
actIssueQty - int 发行总量，单位：股
onlineIssueQty - int 网上发行量, 单位：股
onlineSubCode - string 申购代码
onlineSubMaxQty - int 申购上限, 单位：股
publishPrice - float 发行价格
isProfit - int 是否已盈利 0：上市时尚未盈利 1：上市时已盈利
industryPe - float 行业市盈率
afterPE - float 发行后市盈率

```

#### #获取可用周期列表

```python
get_period_list()

```

释义

参数

返回

#### #ETF申赎清单信息下载

```python
download_etf_info()

```

释义

参数

返回

#### #ETF申赎清单信息获取

```python
get_etf_info()

```

释义

参数

返回

#### #节假日下载

```python
download_holiday_data()

```

释义

参数

返回

#### #获取最新交易日k线数据

```python
get_full_kline(field_list = [], stock_list = [], period = '1m'
    , start_time = '', end_time = '', count = 1
    , dividend_type = 'none', fill_data = True)

```

释义

参数

返回

###### #财务数据接口

#### #获取财务数据

```python
get_financial_data(stock_list, table_list=[], start_time='', end_time='', report_type='report_time')

```

释义

参数

stock_list - list 合约代码列表

table_list - list 财务数据表名称列表

```python
'Balance'          #资产负债表
'Income'           #利润表
'CashFlow'         #现金流量表
'Capital'          #股本表
'Holdernum'        #股东数
'Top10holder'      #十大股东
'Top10flowholder'  #十大流通股东
'Pershareindex'    #每股指标

```

start_time - string 起始时间

end_time - string 结束时间

report_type - string 报表筛选方式

```python
'report_time' 	#截止日期
'announce_time' #披露日期

```

返回

备注

#### #下载财务数据

```python
download_financial_data(stock_list, table_list=[])

```

```python
download_financial_data2(stock_list, table_list=[], start_time='', end_time='', callback=None)

```

释义

参数

stock_list - list 合约代码列表

table_list - list 财务数据表名列表

start_time - string 起始时间

end_time - string 结束时间

callback - func 回调函数

参数为进度信息dict

```python
def on_progress(data):
	print(data)
	# {'finished': 1, 'total': 50, 'stockcode': '000001.SZ', 'message': ''}

```

返回

备注

###### #基础行情信息

#### #获取合约基础信息

```python
get_instrument_detail(stock_code, iscomplete)

```

释义

参数

返回

dict 数据字典，{ field1 : value1, field2 : value2, ... }，找不到指定合约时返回None

iscomplete为False时，返回以下字段

```python
ExchangeID - string 合约市场代码
InstrumentID - string 合约代码
InstrumentName - string 合约名称
ProductID - string 合约的品种ID(期货)
ProductName - string 合约的品种名称(期货)
ExchangeCode - string 交易所代码
UniCode - string 统一规则代码
CreateDate - str 上市日期(期货)
OpenDate - str IPO日期(股票)
ExpireDate - int 退市日或者到期日
PreClose - float 前收盘价格
SettlementPrice - float 前结算价格
UpStopPrice - float 当日涨停价
DownStopPrice - float 当日跌停价
FloatVolume - float 流通股本
TotalVolume - float 总股本
LongMarginRatio - float 多头保证金率
ShortMarginRatio - float 空头保证金率
PriceTick - float 最小价格变动单位
VolumeMultiple - int 合约乘数(对期货以外的品种，默认是1)
MainContract - int 主力合约标记，1、2、3分别表示第一主力合约，第二主力合约，第三主力合约
LastVolume - int 昨日持仓量
InstrumentStatus - int 合约停牌状态
IsTrading - bool 合约是否可交易
IsRecent - bool 是否是近月合约
OpenInterestMultiple - int 交割月持仓倍数 

```

iscomplete为True时，增加会返回更多合约信息字段，例如

```python
ChargeType - int 期货和期权手续费方式 0表示未知，1表示按元/手，2表示按费率，单位为万分比，‱
ChargeOpen - float 开仓手续费(率) 返回-1时该值无效，其余情况参考ChargeType
ChargeClose - float 平仓手续费(率) 返回-1时该值无效，其余情况参考ChargeType
ChargeTodayOpen - float 开今仓(日内开仓)手续费(率) 返回-1时该值无效，其余情况参考ChargeType
ChargeTodayClose - float 平今仓(日内平仓)手续费(率)  返回-1时该值无效，其余情况参考ChargeType
OptionType - int 期权类型 返回-1表示合约为非期权 返回0为期权认购  返回1为期权认沽
......


```

详细合约信息字段见附录-合约信息字段列表

备注

#### #获取合约类型

```python
get_instrument_type(stock_code)

```

释义

参数

返回

dict 数据字典，{ type1 : value1, type2 : value2, ... }，找不到指定合约时返回None

```python
'index'		#指数
'stock'		#股票
'fund'		#基金
'etf'		#ETF

```

备注

#### #获取交易日列表

```python
get_trading_dates(market, start_time='', end_time='', count=-1)

```

#### #获取板块列表

```python
get_sector_list()

```

#### #获取板块成分股列表

```python
get_stock_list_in_sector(sector_name)

```

#### #下载板块分类信息

```python
download_sector_data()

```

#### #创建板块目录节点

```python
create_sector_folder(parent_node, folder_name, overwrite)

```

#### #创建板块

```python
create_sector(parent_node, sector_name, overwrite)

```

#### #添加自定义板块

```python
add_sector(sector_name, stock_list)

```

#### #移除板块成分股

```python
remove_stock_from_sector(sector_name, stock_list)

```

#### #移除自定义板块

```python
remove_sector(sector_name)

```

#### #重置板块

```python
reset_sector(sector_name, stock_list)

```

#### #获取指数成分权重信息

```python
get_index_weight(index_code)

```

#### #下载指数成分权重信息

```python
download_index_weight()

```

##### #附录

###### #行情数据字段列表

#### #tick - 分笔数据

```python
'time'                  #时间戳
'lastPrice'             #最新价
'open'                  #开盘价
'high'                  #最高价
'low'                   #最低价
'lastClose'             #前收盘价
'amount'                #成交总额
'volume'                #成交总量
'pvolume'               #原始成交总量
'stockStatus'           #证券状态
'openInt'               #持仓量
'lastSettlementPrice'   #前结算
'askPrice'              #委卖价
'bidPrice'              #委买价
'askVol'                #委卖量
'bidVol'                #委买量
'transactionNum'		#成交笔数

```

#### #1m / 5m / 1d - K线数据

```python
'time'                  #时间戳
'open'                  #开盘价
'high'                  #最高价
'low'                   #最低价
'close'                 #收盘价
'volume'                #成交量
'amount'                #成交额
'settelementPrice'      #今结算
'openInterest'          #持仓量
'preClose'              #前收价
'suspendFlag'           #停牌标记 0 - 正常 1 - 停牌 -1 - 当日起复牌

```

#### #除权数据

```python
'interest'        		#每股股利（税前，元）
'stockBonus'      		#每股红股（股）
'stockGift'       		#每股转增股本（股）
'allotNum'        		#每股配股数（股）
'allotPrice'      		#配股价格（元）
'gugai'           		#是否股改, 对于股改，在算复权系数时，系统有特殊算法
'dr'              		#除权系数

```

#### #l2quote - level2实时行情快照

```python
'time'                  #时间戳
'lastPrice'             #最新价
'open'                  #开盘价
'high'                  #最高价
'low'                   #最低价
'amount'                #成交额
'volume'                #成交总量
'pvolume'               #原始成交总量
'openInt'               #持仓量
'stockStatus'           #证券状态
'transactionNum'        #成交笔数
'lastClose'             #前收盘价
'lastSettlementPrice'   #前结算
'settlementPrice'       #今结算
'pe'                    #市盈率
'askPrice'              #多档委卖价
'bidPrice'              #多档委买价
'askVol'                #多档委卖量
'bidVol'                #多档委买量

```

#### #l2order - level2逐笔委托

```python
'time'                  #时间戳
'price'                 #委托价
'volume'                #委托量
'entrustNo'             #委托号
'entrustType'           #委托类型
'entrustDirection'      #委托方向

```

#### #l2transaction - level2逐笔成交

```python
'time'                  #时间戳
'price'                 #成交价
'volume'                #成交量
'amount'                #成交额
'tradeIndex'            #成交记录号
'buyNo'                 #买方委托号
'sellNo'                #卖方委托号
'tradeType'             #成交类型
'tradeFlag'             #成交标志

```

#### #l2quoteaux - level2实时行情补充（总买总卖）

```python
'time'                  #时间戳
'avgBidPrice'           #委买均价
'totalBidQuantity'      #委买总量
'avgOffPrice'           #委卖均价
'totalOffQuantity'      #委卖总量
'withdrawBidQuantity'   #买入撤单总量
'withdrawBidAmount'     #买入撤单总额
'withdrawOffQuantity'   #卖出撤单总量
'withdrawOffAmount'     #卖出撤单总额

```

#### #l2orderqueue - level2委买委卖一档委托队列

```python
'time'                  #时间戳
'bidLevelPrice'         #委买价
'bidLevelVolume'        #委买量
'offerLevelPrice'       #委卖价
'offerLevelVolume'      #委卖量
'bidLevelNumber'        #委买数量
'offLevelNumber'        #委卖数量

```

###### #数据字典

#### #证券状态

```python
0,10 - 默认为未知
11 - 开盘前S
12 - 集合竞价时段C
13 - 连续交易T
14 - 休市B
15 - 闭市E
16 - 波动性中断V
17 - 临时停牌P
18 - 收盘集合竞价U
19 - 盘中集合竞价M
20 - 暂停交易至闭市N
21 - 获取字段异常
22 - 盘后固定价格行情
23 - 盘后固定价格行情完毕

```

#### #委托类型

```python
0 - 未知
1 - 正常交易业务
2 - 即时成交剩余撤销
3 - ETF基金申报
4 - 最优五档即时成交剩余撤销
5 - 全额成交或撤销
6 - 本方最优价格
7 - 对手方最优价格

```

#### #委托方向

```python
1 - 买入
2 - 卖出
3 - 撤买（上交所）
4 - 撤卖（上交所）

```

#### #成交标志

```python
0 - 未知
1 - 外盘
2 - 内盘
3 - 撤单（深交所）

```

#### #现金替代标志

```python
0 - 禁止现金替代（必须有股票）
1 - 允许现金替代（先用股票，股票不足的话用现金替代
2 - 必须现金替代
3 - 非沪市（股票）退补现金替代
4 - 非沪市（股票）必须现金替代
5 - 非沪深退补现金替代
6 - 非沪深必须现金替代
7 - 港市退补现金替代（仅适用于跨沪深ETF产品）
8 - 港市必须现金替代（仅适用于跨沪深港ETF产品）

```

###### #财务数据字段列表

#### #Balance - 资产负债表

```python
'm_anntime'                                 #披露日期
'm_timetag'                                 #截止日期
'internal_shoule_recv'                      #内部应收款
'fixed_capital_clearance'                   #固定资产清理
'should_pay_money'                          #应付分保账款
'settlement_payment'                        #结算备付金
'receivable_premium'                        #应收保费
'accounts_receivable_reinsurance'           #应收分保账款
'reinsurance_contract_reserve'              #应收分保合同准备金
'dividends_payable'                         #应收股利
'tax_rebate_for_export'                     #应收出口退税
'subsidies_receivable'                      #应收补贴款
'deposit_receivable'                        #应收保证金
'apportioned_cost'                          #待摊费用
'profit_and_current_assets_with_deal'       #待处理流动资产损益
'current_assets_one_year'                   #一年内到期的非流动资产
'long_term_receivables'                     #长期应收款
'other_long_term_investments'               #其他长期投资
'original_value_of_fixed_assets'            #固定资产原值
'net_value_of_fixed_assets'                 #固定资产净值
'depreciation_reserves_of_fixed_assets'     #固定资产减值准备
'productive_biological_assets'              #生产性生物资产
'public_welfare_biological_assets'          #公益性生物资产
'oil_and_gas_assets'                        #油气资产
'development_expenditure'                   #开发支出
'right_of_split_share_distribution'         #股权分置流通权
'other_non_mobile_assets'                   #其他非流动资产
'handling_fee_and_commission'               #应付手续费及佣金
'other_payables'                            #其他应交款
'margin_payable'                            #应付保证金
'internal_accounts_payable'                 #内部应付款
'advance_cost'                              #预提费用
'insurance_contract_reserve'                #保险合同准备金
'broker_buying_and_selling_securities'      #代理买卖证券款
'acting_underwriting_securities'            #代理承销证券款
'international_ticket_settlement'           #国际票证结算
'domestic_ticket_settlement'                #国内票证结算
'deferred_income'                           #递延收益
'short_term_bonds_payable'                  #应付短期债券
'long_term_deferred_income'                 #长期递延收益
'undetermined_investment_losses'            #未确定的投资损失
'quasi_distribution_of_cash_dividends'      #拟分配现金股利
'provisions_not'                            #预计负债
'cust_bank_dep'                             #吸收存款及同业存放
'provisions'                                #预计流动负债
'less_tsy_stk'                              #减:库存股
'cash_equivalents'                          #货币资金
'loans_to_oth_banks'                        #拆出资金
'tradable_fin_assets'                       #交易性金融资产
'derivative_fin_assets'                     #衍生金融资产
'bill_receivable'                           #应收票据
'account_receivable'                        #应收账款
'advance_payment'                           #预付款项
'int_rcv'                                   #应收利息
'other_receivable'                          #其他应收款
'red_monetary_cap_for_sale'                 #买入返售金融资产
'agency_bus_assets'                         #以公允价值计量且其变动计入当期损益的金融资产
'inventories'                               #存货
'other_current_assets'                      #其他流动资产
'total_current_assets'                      #流动资产合计
'loans_and_adv_granted'                     #发放贷款及垫款
'fin_assets_avail_for_sale'                 #可供出售金融资产
'held_to_mty_invest'                        #持有至到期投资
'long_term_eqy_invest'                      #长期股权投资
'invest_real_estate'                        #投资性房地产
'accumulated_depreciation'                  #累计折旧
'fix_assets'                                #固定资产
'constru_in_process'                        #在建工程
'construction_materials'                    #工程物资
'long_term_liabilities'                     #长期负债
'intang_assets'                             #无形资产
'goodwill'                                  #商誉
'long_deferred_expense'                     #长期待摊费用
'deferred_tax_assets'                       #递延所得税资产
'total_non_current_assets'                  #非流动资产合计
'tot_assets'                                #资产总计
'shortterm_loan'                            #短期借款
'borrow_central_bank'                       #向中央银行借款
'loans_oth_banks'                           #拆入资金
'tradable_fin_liab'                         #交易性金融负债
'derivative_fin_liab'                       #衍生金融负债
'notes_payable'                             #应付票据
'accounts_payable'                          #应付账款
'advance_peceipts'                          #预收账款
'fund_sales_fin_assets_rp'                  #卖出回购金融资产款
'empl_ben_payable'                          #应付职工薪酬
'taxes_surcharges_payable'                  #应交税费
'int_payable'                               #应付利息
'dividend_payable'                          #应付股利
'other_payable'                             #其他应付款
'non_current_liability_in_one_year'         #一年内到期的非流动负债
'other_current_liability'                   #其他流动负债
'total_current_liability'                   #流动负债合计
'long_term_loans'                           #长期借款
'bonds_payable'                             #应付债券
'longterm_account_payable'                  #长期应付款
'grants_received'                           #专项应付款
'deferred_tax_liab'                         #递延所得税负债
'other_non_current_liabilities'             #其他非流动负债
'non_current_liabilities'                   #非流动负债合计
'tot_liab'                                  #负债合计
'cap_stk'                                   #实收资本(或股本)
'cap_rsrv'                                  #资本公积
'specific_reserves'                         #专项储备
'surplus_rsrv'                              #盈余公积
'prov_nom_risks'                            #一般风险准备
'undistributed_profit'                      #未分配利润
'cnvd_diff_foreign_curr_stat'               #外币报表折算差额
'tot_shrhldr_eqy_excl_min_int'              #归属于母公司股东权益合计
'minority_int'                              #少数股东权益
'total_equity'                              #所有者权益合计
'tot_liab_shrhldr_eqy'                      #负债和股东权益总计

```

#### #Income - 利润表

```python
'm_anntime'                                 #披露日期
'm_timetag'                                 #截止日期
'revenue_inc'                               #营业收入
'earned_premium'                            #已赚保费
'real_estate_sales_income'                  #房地产销售收入
'total_operating_cost'                      #营业总成本
'real_estate_sales_cost'                    #房地产销售成本
'research_expenses'                         #研发费用
'surrender_value'                           #退保金
'net_payments'                              #赔付支出净额
'net_withdrawal_ins_con_res'                #提取保险合同准备金净额
'policy_dividend_expenses'                  #保单红利支出
'reinsurance_cost'                          #分保费用
'change_income_fair_value'                  #公允价值变动收益
'futures_loss'                              #期货损益
'trust_income'                              #托管收益
'subsidize_revenue'                         #补贴收入
'other_business_profits'                    #其他业务利润
'net_profit_excl_merged_int_inc'            #被合并方在合并前实现净利润
'int_inc'                                   #利息收入
'handling_chrg_comm_inc'                    #手续费及佣金收入
'less_handling_chrg_comm_exp'               #手续费及佣金支出
'other_bus_cost'                            #其他业务成本
'plus_net_gain_fx_trans'                    #汇兑收益
'il_net_loss_disp_noncur_asset'             #非流动资产处置收益
'inc_tax'                                   #所得税费用
'unconfirmed_invest_loss'                   #未确认投资损失
'net_profit_excl_min_int_inc'               #归属于母公司所有者的净利润
'less_int_exp'                              #利息支出
'other_bus_inc'                             #其他业务收入
'revenue'                                   #营业总收入
'total_expense'                             #营业成本
'less_taxes_surcharges_ops'                 #营业税金及附加
'sale_expense'                              #销售费用
'less_gerl_admin_exp'                       #管理费用
'financial_expense'                         #财务费用
'less_impair_loss_assets'                   #资产减值损失
'plus_net_invest_inc'                       #投资收益
'incl_inc_invest_assoc_jv_entp'             #联营企业和合营企业的投资收益
'oper_profit'                               #营业利润
'plus_non_oper_rev'                         #营业外收入
'less_non_oper_exp'                         #营业外支出
'tot_profit'                                #利润总额
'net_profit_incl_min_int_inc'               #净利润
'net_profit_incl_min_int_inc_after'         #净利润(扣除非经常性损益后)
'minority_int_inc'                          #少数股东损益
's_fa_eps_basic'                            #基本每股收益
's_fa_eps_diluted'                          #稀释每股收益
'total_income'                              #综合收益总额
'total_income_minority'                     #归属于少数股东的综合收益总额
'other_compreh_inc'                         #其他收益

```

#### #CashFlow - 现金流量表

```python
'm_anntime'                                 #披露日期
'm_timetag'                                 #截止日期
'cash_received_ori_ins_contract_pre'        #收到原保险合同保费取得的现金
'net_cash_received_rei_ope'                 #收到再保险业务现金净额
'net_increase_insured_funds'                #保户储金及投资款净增加额
'Net'                                       #处置交易性金融资产净增加额 increase_in_disposal
'cash_for_interest'                         #收取利息、手续费及佣金的现金
'net_increase_in_repurchase_funds'          #回购业务资金净增加额
'cash_for_payment_original_insurance'       #支付原保险合同赔付款项的现金
'cash_payment_policy_dividends'             #支付保单红利的现金
'disposal_other_business_units'             #处置子公司及其他收到的现金
'cash_received_from_pledges'                #减少质押和定期存款所收到的现金
'cash_paid_for_investments'                 #投资所支付的现金
'net_increase_in_pledged_loans'             #质押贷款净增加额
'cash_paid_by_subsidiaries'                 #取得子公司及其他营业单位支付的现金净额
'increase_in_cash_paid'                     #增加质押和定期存款所支付的现金 
'cass_received_sub_abs'                     #其中子公司吸收现金
'cass_received_sub_investments'             #其中:子公司支付给少数股东的股利、利润
'minority_shareholder_profit_loss'          #少数股东损益
'unrecognized_investment_losses'            #未确认的投资损失
'ncrease_deferred_income'                   #递延收益增加(减:减少)
'projected_liability'                       #预计负债
'increase_operational_payables'             #经营性应付项目的增加
'reduction_outstanding_amounts_less'        #已完工尚未结算款的减少(减:增加)
'reduction_outstanding_amounts_more'        #已结算尚未完工款的增加(减:减少)
'goods_sale_and_service_render_cash'        #销售商品、提供劳务收到的现金
'net_incr_dep_cob'                          #客户存款和同业存放款项净增加额
'net_incr_loans_central_bank'               #向中央银行借款净增加额(万元
'net_incr_fund_borr_ofi'                    #向其他金融机构拆入资金净增加额
'net_incr_fund_borr_ofi'                    #拆入资金净增加额
'tax_levy_refund'                           #收到的税费与返还
'cash_paid_invest'                          #投资支付的现金
'other_cash_recp_ral_oper_act'              #收到的其他与经营活动有关的现金
'stot_cash_inflows_oper_act'                #经营活动现金流入小计
'goods_and_services_cash_paid'              #购买商品、接受劳务支付的现金
'net_incr_clients_loan_adv'                 #客户贷款及垫款净增加额
'net_incr_dep_cbob'                         #存放中央银行和同业款项净增加额
'handling_chrg_paid'                        #支付利息、手续费及佣金的现金
'cash_pay_beh_empl'                         #支付给职工以及为职工支付的现金
'pay_all_typ_tax'                           #支付的各项税费
'other_cash_pay_ral_oper_act'               #支付其他与经营活动有关的现金
'stot_cash_outflows_oper_act'               #经营活动现金流出小计
'net_cash_flows_oper_act'                   #经营活动产生的现金流量净额
'cash_recp_disp_withdrwl_invest'            #收回投资所收到的现金
'cash_recp_return_invest'                   #取得投资收益所收到的现金
'net_cash_recp_disp_fiolta'                 #处置固定资产、无形资产和其他长期投资收到的现金
'other_cash_recp_ral_inv_act'               #收到的其他与投资活动有关的现金
'stot_cash_inflows_inv_act'                 #投资活动现金流入小计
'cash_pay_acq_const_fiolta'                 #购建固定资产、无形资产和其他长期投资支付的现金
'other_cash_pay_ral_oper_act'               #支付其他与投资的现金
'stot_cash_outflows_inv_act'                #投资活动现金流出小计
'net_cash_flows_inv_act'                    #投资活动产生的现金流量净额
'cash_recp_cap_contrib'                     #吸收投资收到的现金
'cash_recp_borrow'                          #取得借款收到的现金
'proc_issue_bonds'                          #发行债券收到的现金
'other_cash_recp_ral_fnc_act'               #收到其他与筹资活动有关的现金
'stot_cash_inflows_fnc_act'                 #筹资活动现金流入小计
'cash_prepay_amt_borr'                      #偿还债务支付现金
'cash_pay_dist_dpcp_int_exp'                #分配股利、利润或偿付利息支付的现金
'other_cash_pay_ral_fnc_act'                #支付其他与筹资的现金
'stot_cash_outflows_fnc_act'                #筹资活动现金流出小计
'net_cash_flows_fnc_act'                    #筹资活动产生的现金流量净额
'eff_fx_flu_cash'                           #汇率变动对现金的影响
'net_incr_cash_cash_equ'                    #现金及现金等价物净增加额
'cash_cash_equ_beg_period'                  #期初现金及现金等价物余额
'cash_cash_equ_end_period'                  #期末现金及现金等价物余额
'net_profit'                                #净利润
'plus_prov_depr_assets'                     #资产减值准备
'depr_fa_coga_dpba'                         #固定资产折旧、油气资产折耗、生产性物资折旧
'amort_intang_assets'                       #无形资产摊销
'amort_lt_deferred_exp'                     #长期待摊费用摊销
'decr_deferred_exp'                         #待摊费用的减少
'incr_acc_exp'                              #预提费用的增加
'loss_disp_fiolta'                          #处置固定资产、无形资产和其他长期资产的损失
'loss_scr_fa'                               #固定资产报废损失
'loss_fv_chg'                               #公允价值变动损失
'fin_exp'                                   #财务费用
'invest_loss'                               #投资损失
'decr_deferred_inc_tax_assets'              #递延所得税资产减少
'incr_deferred_inc_tax_liab'                #递延所得税负债增加
'decr_inventories'                          #存货的减少
'decr_oper_payable'                         #经营性应收项目的减少
'others'                                    #其他
'im_net_cash_flows_oper_act'                #经营活动产生现金流量净额
'conv_debt_into_cap'                        #债务转为资本
'conv_corp_bonds_due_within_1y'             #一年内到期的可转换公司债券
'fa_fnc_leases'                             #融资租入固定资产
'end_bal_cash'                              #现金的期末余额
'less_beg_bal_cash'                         #现金的期初余额
'plus_end_bal_cash_equ'                     #现金等价物的期末余额
'less_beg_bal_cash_equ'                     #现金等价物的期初余额
'im_net_incr_cash_cash_equ'                 #现金及现金等价物的净增加额
'tax_levy_refund'                           #收到的税费返还

```

#### #PershareIndex - 主要指标

```python
's_fa_ocfps'                                #每股经营活动现金流量
's_fa_bps'                                  #每股净资产
's_fa_eps_basic'                            #基本每股收益
's_fa_eps_diluted'                          #稀释每股收益
's_fa_undistributedps'                      #每股未分配利润
's_fa_surpluscapitalps'                     #每股资本公积金
'adjusted_earnings_per_share'               #扣非每股收益
'du_return_on_equity'                       #净资产收益率
'sales_gross_profit'                        #销售毛利率
'inc_revenue_rate'                          #主营收入同比增长
'du_profit_rate'                            #净利润同比增长
'inc_net_profit_rate'                       #归属于母公司所有者的净利润同比增长
'adjusted_net_profit_rate'                  #扣非净利润同比增长
'inc_total_revenue_annual'                  #营业总收入滚动环比增长
'inc_net_profit_to_shareholders_annual'     #归属净利润滚动环比增长
'adjusted_profit_to_profit_annual'          #扣非净利润滚动环比增长
'equity_roe'                                #加权净资产收益率
'net_roe'                                   #摊薄净资产收益率
'total_roe'                                 #摊薄总资产收益率
'gross_profit'                              #毛利率
'net_profit'                                #净利率
'actual_tax_rate'                           #实际税率
'pre_pay_operate_income'                    #预收款 / 营业收入
'sales_cash_flow'                           #销售现金流 / 营业收入
'gear_ratio'                                #资产负债比率
'inventory_turnover'                        #存货周转率
'm_anntime'                                 #公告日
'm_timetag'                                 #报告截止日

```

#### #Capital - 股本表

```python
'total_capital'                             #总股本
'circulating_capital'                       #已上市流通A股
'restrict_circulating_capital'              #限售流通股份
'm_timetag'                                 #报告截止日
'm_anntime'                                 #公告日

```

#### #Top10holder/Top10flowholder - 十大股东/十大流通股东

```python
'declareDate'                                #公告日期
'endDate'                                    #截止日期
'name'                                       #股东名称
'type'                                       #股东类型
'quantity'                                   #持股数量
'reason'                                     #变动原因
'ratio'                                      #持股比例
'nature'                                     #股份性质
'rank'                                       #持股排名

```

#### #Holdernum - 股东数

```python
'declareDate'                                 #公告日期
'endDate'                                     #截止日期
'shareholder'                                 #股东总数
'shareholderA'                                #A股东户数
'shareholderB'                                #B股东户数
'shareholderH'                                #H股东户数
'shareholderFloat'                            #已流通股东户数
'shareholderOther'                            #未流通股东户数

```

###### #合约信息字段列表

```python
'ExchangeID' 				#合约市场代码
'InstrumentID' 				#合约代码
'InstrumentName' 			#合约名称
'Abbreviation' 				#合约名称的拼音简写
'ProductID' 				#合约的品种ID（期货）
'ProductName' 				#合约的品种名称（期货）
'UnderlyingCode' 			#标的合约
'ExtendName' 				#扩位名称
'ExchangeCode' 				#交易所代码
'RzrkCode' 					#rzrk代码
'UniCode' 					#统一规则代码
'CreateDate' 				#上市日期（期货）
'OpenDate' 					#IPO日期（股票）
'ExpireDate' 				#退市日或者到期日
'PreClose' 					#前收盘价格
'SettlementPrice' 			#前结算价格
'UpStopPrice' 				#当日涨停价
'DownStopPrice' 			#当日跌停价
'FloatVolume' 				#流通股本
'TotalVolume' 				#总股本
'AccumulatedInterest' 		#自上市付息日起的累积未付利息额（债券）
'LongMarginRatio' 			#多头保证金率
'ShortMarginRatio' 			#空头保证金率
'PriceTick' 				#最小变价单位
'VolumeMultiple' 			#合约乘数（对期货以外的品种，默认是1）
'MainContract' 				#主力合约标记，1、2、3分别表示第一主力合约，第二主力合约，第三主力合约
'MaxMarketOrderVolume' 		#市价单最大下单量
'MinMarketOrderVolume' 		#市价单最小下单量
'MaxLimitOrderVolume' 		#限价单最大下单量
'MinLimitOrderVolume' 		#限价单最小下单量
'MaxMarginSideAlgorithm' 	#上期所大单边的处理算法
'DayCountFromIPO' 			#自IPO起经历的交易日总数
'LastVolume' 				#昨日持仓量
'InstrumentStatus' 			#合约停牌状态
'IsTrading' 				#合约是否可交易
'IsRecent' 					#是否是近月合约
'IsContinuous' 				#是否是连续合约
'bNotProfitable' 			#是否非盈利状态
'bDualClass' 				#是否同股不同权
'ContinueType' 				#连续合约类型
'secuCategory' 				#证券分类
'secuAttri' 				#证券属性
'MaxMarketSellOrderVolume' 	#市价卖单最大单笔下单量
'MinMarketSellOrderVolume' 	#市价卖单最小单笔下单量
'MaxLimitSellOrderVolume' 	#限价卖单最大单笔下单量
'MinLimitSellOrderVolume' 	#限价卖单最小单笔下单量
'MaxFixedBuyOrderVol' 		#盘后定价委托数量的上限（买）
'MinFixedBuyOrderVol' 		#盘后定价委托数量的下限（买）
'MaxFixedSellOrderVol' 		#盘后定价委托数量的上限（卖）
'MinFixedSellOrderVol' 		#盘后定价委托数量的下限（卖）
'HSGTFlag' 					#标识港股是否为沪港通或深港通标的证券。沪港通:0-非标的，1-标的，2-历史标的；深港通:0-非标的，3-标的，4-历史标的，5-是沪港通也是深港通
'BondParValue' 				#债券面值
'QualifiedType' 			#投资者适当性管理分类
'PriceTickType' 			#价差类别（港股用），1-股票，3-债券，4-期权，5-交易所买卖基金
'tradingStatus' 			#交易状态
'OptUnit' 					#期权合约单位
'MarginUnit' 				#期权单位保证金
'OptUndlCode' 				#期权标的证券代码或可转债正股标的证券代码
'OptUndlMarket' 			#期权标的证券市场或可转债正股标的证券市场
'OptLotSize' 				#期权整手数
'OptExercisePrice' 			#期权行权价或可转债转股价
'NeeqExeType' 				#全国股转转让类型，1-协议转让方式，2-做市转让方式，3-集合竞价+连续竞价转让方式（当前全国股转并未实现），4-集合竞价转让
'OptExchFixedMargin' 		#交易所期权合约保证金不变部分
'OptExchMiniMargin' 		#交易所期权合约最小保证金
'Ccy' 						#币种
'IbSecType' 				#IB安全类型，期货或股票
'OptUndlRiskFreeRate' 		#期权标的无风险利率
'OptUndlHistoryRate' 		#期权标的历史波动率
'EndDelivDate' 				#期权行权终止日
'RegisteredCapital' 		#注册资本（单位:百万）
'MaxOrderPriceRange' 		#最大有效申报范围
'MinOrderPriceRange' 		#最小有效申报范围
'VoteRightRatio' 			#同股同权比例
'm_nMinRepurchaseDaysLimit' #最小回购天数
'm_nMaxRepurchaseDaysLimit' #最大回购天数
'DeliveryYear' 				#交割年份
'DeliveryMonth' 			#交割月
'ContractType' 				#标识期权，1-过期，2-当月，3-下月，4-下季，5-隔季，6-隔下季
'ProductTradeQuota' 		#期货品种交易配额
'ContractTradeQuota' 		#期货合约交易配额
'ProductOpenInterestQuota' 	#期货品种持仓配额
'ContractOpenInterestQuota' #期货合约持仓配额
'ChargeType' 				#期货和期权手续费方式，0-未知，1-按元/手，2-按费率
'ChargeOpen' 				#开仓手续费率，-1表示没有
'ChargeClose' 				#平仓手续费率，-1表示没有
'ChargeClose'				#平仓手续费率，-1表示没有
'ChargeTodayOpen'			#开今仓（日内开仓）手续费率，-1表示没有
'ChargeTodayClose'			#平今仓（日内平仓）手续费率，-1表示没有
'OptionType'				#期权类型，-1为非期权，0为期权认购，1为期权认沽
'OpenInterestMultiple'		#交割月持仓倍数

```

###### #代码示例

#### #时间戳转换

```python
import time
def conv_time(ct):
    '''
    conv_time(1476374400000) --> '20161014000000.000'
    '''
    local_time = time.localtime(ct / 1000)
    data_head = time.strftime('%Y%m%d%H%M%S', local_time)
    data_secs = (ct - int(ct)) * 1000
    time_stamp = '%s.%03d' % (data_head, data_secs)
    return time_stamp

```



---

### #行情示例

**来源**: [https://dict.thinktrader.net/nativeApi/code_examples.html](https://dict.thinktrader.net/nativeApi/code_examples.html)



##### #行情示例

###### #获取行情示例

```python
#### 用前须知

##### xtdata提供和MiniQmt的交互接口，本质是和MiniQmt建立连接，由MiniQmt处理行情数据请求，再把结果回传返回到python层。使用的行情服务器以及能获取到的行情数据和MiniQmt是一致的，要检查数据或者切换连接时直接操作MiniQmt即可。

##### 对于数据获取接口，使用时需要先确保MiniQmt已有所需要的数据，如果不足可以通过补充数据接口补充，再调用数据获取接口获取。

##### 对于订阅接口，直接设置数据回调，数据到来时会由回调返回。订阅接收到的数据一般会保存下来，同种数据不需要再单独补充。

#### 代码讲解

#### 从本地python导入xtquant库，如果出现报错则说明安装失败
from xtquant import xtdata
import time

#### 设定一个标的列表
code_list = ["000001.SZ"]
#### 设定获取数据的周期
period = "1d"

#### 下载标的行情数据
if 1:
    ## 为了方便用户进行数据管理，xtquant的大部分历史数据都是以压缩形式存储在本地的
    ## 比如行情数据，需要通过download_history_data下载，财务数据需要通过
    ## 所以在取历史数据之前，我们需要调用数据下载接口，将数据下载到本地
    for i in code_list:
        xtdata.download_history_data(i,period=period,incrementally=True) # 增量下载行情数据（开高低收,等等）到本地
    
    xtdata.download_financial_data(code_list) # 下载财务数据到本地
    xtdata.download_sector_data() # 下载板块数据到本地
    # 更多数据的下载方式可以通过数据字典查询

#### 读取本地历史行情数据
history_data = xtdata.get_market_data_ex([],code_list,period=period,count=-1)
print(history_data)
print("=" * 20)

#### 如果需要盘中的实时行情，需要向服务器进行订阅后才能获取
#### 订阅后，get_market_data函数于get_market_data_ex函数将会自动拼接本地历史行情与服务器实时行情

#### 向服务器订阅数据
for i in code_list:
    xtdata.subscribe_quote(i,period=period,count=-1) # 设置count = -1来取到当天所有实时行情

#### 等待订阅完成
time.sleep(1)

#### 获取订阅后的行情
kline_data = xtdata.get_market_data_ex([],code_list,period=period)
print(kline_data)

#### 获取订阅后的行情，并以固定间隔进行刷新,预期会循环打印10次
for i in range(10):
    # 这边做演示，就用for来循环了，实际使用中可以用while True
    kline_data = xtdata.get_market_data_ex([],code_list,period=period)
    print(kline_data)
    time.sleep(3) # 三秒后再次获取行情

#### 如果不想用固定间隔触发，可以以用订阅后的回调来执行
#### 这种模式下当订阅的callback回调函数将会异步的执行，每当订阅的标的tick发生变化更新，callback回调函数就会被调用一次
#### 本地已有的数据不会触发callback
    
#### 定义的回测函数
    ## 回调函数中，data是本次触发回调的数据，只有一条
def f(data):
    # print(data)
    
    code_list = list(data.keys())    # 获取到本次触发的标的代码

    kline_in_callabck = xtdata.get_market_data_ex([],code_list,period = period)    # 在回调中获取klines数据
    print(kline_in_callabck)

for i in code_list:
    xtdata.subscribe_quote(i,period=period,count=-1,callback=f) # 订阅时设定回调函数

#### 使用回调时，必须要同时使用xtdata.run()来阻塞程序，否则程序运行到最后一行就直接结束退出了。
xtdata.run()




```

###### #连接VIP服务器

```python
#### 导入 xtdatacenter 模块
import sys

print("Python 版本：", sys.version)


import time
import pandas as pd
from xtquant import xtdatacenter as xtdc
from xtquant import xtdata
'''  
设置用于登录行情服务的token，此接口应该先于 init_quote 调用

token可以从投研用户中心获取
https://xuntou.net/#/userInfo
'''
xtdc.set_token('这里输入token')

'''
设置连接池,使服务器只在连接池内优选

建议将VIP服务器设为连接池
'''
addr_list = [
    '115.231.218.73:55310', 
    '115.231.218.79:55310', 
    '42.228.16.211:55300',
    '42.228.16.210:55300',
    '36.99.48.20:55300',
    '36.99.48.21:55300'
    ]
xtdc.set_allow_optmize_address(addr_list)

xtdc.set_kline_mirror_enabled(True) # 开启K线全推功能(vip),以获取全市场实时K线数据


"""
初始化
"""
xtdc.init()
##### 监听端口
port = xtdc.listen(port = 58621) # 指定固定端口进行连接
#### port = xtdc.listen(port = (58620, 58630))[1] 通过指定port范围，可以让xtdc在范围内自动寻找可用端口

xtdata.connect(port=port)

print('-----连接上了------')
print(xtdata.data_dir)



servers = xtdata.get_quote_server_status()
#### print(servers)
for k, v in servers.items():
    print(k, v)

xtdata.run()


```

###### #连接指定服务器

```python

import time
from xtquant import xtdata

#用token方式连接，不需要账号密码
#其他连接方式，需要账号密码
info = {"ip": '115.231.218.73', "port": 55300, "username": '', "pwd": ''}

connect_success = 0
def func(d):
    ip = d.get('ip', '')
    port = d.get('port')
    status = d.get('status', 'disconnected')

    global connect_success
    if ip == info['ip'] and port == info['port']:
        if status == 'connected':
            connect_success = 1
        else:
            connect_success = 2

#### 注册连接回调信息
xtdata.watch_quote_server_status(func)

#### 行情连接
qs = xtdata.QuoteServer(info)
qs.connect()

#### 获取当前数据连接站点
data_server_info = xtdata.get_quote_server_status()
#### 显示当前数据连接站点
if 1:
    for k,v in data_server_info.items():
        print(f"data:{k}, connect info:{v.info}")


#### 等待连接状态
while connect_success == 0:
    time.sleep(0.3)

if connect_success == 2:
    print("连接失败")


```

###### #指定初始化行情连接范围

```python
if 1:
    from xtquant import xtdatacenter as xtdc

    ## 设置数据目录
    xtdc.set_data_home_dir('data')

    ## 设置token
    token = "你的token"
    xtdc.set_token(token)

    ## 限定行情站点的优选范围
    opt_list = [
        '115.231.218.73:55310',
        '115.231.218.79:55310',
        '42.228.16.210:55300',
        '42.228.16.211:55300',
        '36.99.48.20:55300',
        '36.99.48.21:55300',
    ]
    xtdc.set_allow_optmize_address(opt_list)

    ## 开启指定市场的K线全推
    xtdc.set_kline_mirror_markets(['SH', 'SZ', 'BJ'])

    ## 设置要初始化的市场列表
    init_markets = [
        'SH', 'SZ', 'BJ',
        #'DF', 'GF', 'IF', 'SF', 'ZF', 'INE',
        #'SHO', 'SZO',
    ]
    xtdc.set_init_markets(init_markets)

    ## 初始化xtdc模块
    xtdc.init(start_local_service = False)

    ## 监听端口
    #xtdc.listen(port = 58620)
    listen_port = xtdc.listen(port = (58620, 58650))

    #import code; code.interact(local = locals())


import xtquant.xtdata as xtdata

xtdata.connect(port = listen_port)



import code; code.interact(local = locals())





```

###### #订阅全推数据/下载历史数据

```python

#### coding:utf-8
import time

from xtquant import xtdata

code = '600000.SH'

#取全推数据
full_tick = xtdata.get_full_tick([code])
print('全推数据 日线最新值', full_tick)

#下载历史数据 下载接口本身不返回数据
xtdata.download_history_data(code, period='1m', start_time='20230701')

#订阅最新行情
def callback_func(data):
    print('回调触发', data)

xtdata.subscribe_quote(code, period='1m', count=-1, callback= callback_func)
data = xtdata.get_market_data(['close'], [code], period='1m', start_time='20230701')
print('一次性取数据', data)

#死循环 阻塞主线程退出
xtdata.run()


```

###### #获取对手价

```python
#### 以卖出为例

import pandas as pd
import numpy as np
from xtquant import xtdata

to_do_trade_list = ["000001.SZ"]
tick = xtdata.get_full_tick(to_do_trade_list)


#### 取买一价为对手价，若买一价为0，说明已经跌停，则取最新价
for i in tick:
    fix_price = tick[i]["bidPrice"][0] if tick[i]["bidPrice"][0] != 0 else tick[i]["lastPrice"]
    print(fix_price)

```

```python
10.01

```

###### #复权计算方式

```python
#coding:utf-8

import numpy as np
import pandas as pd

from xtquant import xtdata

#def gen_divid_ratio(quote_datas, divid_datas):
####    drl = []
####    for qi in range(len(quote_datas)):
####        q = quote_datas.iloc[qi]
####        dr = 1.0
####        for di in range(len(divid_datas)):
####            d = divid_datas.iloc[di]
####            if d.name <= q.name:
####                dr *= d['dr']
####        drl.append(dr)
####    return pd.DataFrame(drl, index = quote_datas.index, columns = quote_datas.columns)

def gen_divid_ratio(quote_datas, divid_datas):
    drl = []
    dr = 1.0
    qi = 0
    qdl = len(quote_datas)
    di = 0
    ddl = len(divid_datas)
    while qi < qdl and di < ddl:
        qd = quote_datas.iloc[qi]
        dd = divid_datas.iloc[di]
        if qd.name >= dd.name:
            dr *= dd['dr']
            di += 1
        if qd.name <= dd.name:
            drl.append(dr)
            qi += 1
    while qi < qdl:
        drl.append(dr)
        qi += 1
    return pd.DataFrame(drl, index = quote_datas.index, columns = quote_datas.columns)

def process_forward_ratio(quote_datas, divid_datas):
    drl = gen_divid_ratio(quote_datas, divid_datas)
    drlf = drl / drl.iloc[-1]
    result = (quote_datas * drlf).apply(lambda x: round(x, 2))
    return result

def process_backward_ratio(quote_datas, divid_datas):
    drl = gen_divid_ratio(quote_datas, divid_datas)
    result = (quote_datas * drl).apply(lambda x: round(x, 2))
    return result

def process_forward(quote_datas1, divid_datas):
    quote_datas = quote_datas1.copy()
    def calc_front(v, d):
        return ((v - d['interest'] + d['allotPrice'] * d['allotNum'])
            / (1 + d['allotNum'] + d['stockBonus'] + d['stockGift']))
    for qi in range(len(quote_datas)):
        q = quote_datas.iloc[qi]
        for di in range(len(divid_datas)):
            d = divid_datas.iloc[di]
            if d.name <= q.name:
                continue
            q.iloc[0] = calc_front(q.iloc[0], d)
    return quote_datas

def process_backward(quote_datas1, divid_datas):
    quote_datas = quote_datas1.copy()
    def calc_back(v, d):
        return ((v * (1.0 + d['stockGift'] + d['stockBonus'] + d['allotNum'])
            + d['interest'] - d['allotNum'] * d['allotPrice']))
    for qi in range(len(quote_datas)):
        q = quote_datas.iloc[qi]
        for di in range(len(divid_datas) - 1, -1, -1):
            d = divid_datas.iloc[di]
            if d.name > q.name:
                continue
            q.iloc[0] = calc_back(q.iloc[0], d)
    return quote_datas


#--------------------------------

s = '002594.SZ'

#xtdata.download_history_data(s, '1d', '20100101', '')

dd = xtdata.get_divid_factors(s)
print(dd)

#复权计算用于处理价格字段
field_list = ['open', 'high', 'low', 'close']
datas_ori = xtdata.get_market_data(field_list, [s], '1d', dividend_type = 'none')['close'].T
#print(datas_ori)

#等比前复权
datas_forward_ratio = process_forward_ratio(datas_ori, dd)
print('datas_forward_ratio', datas_forward_ratio)

#等比后复权
datas_backward_ratio = process_backward_ratio(datas_ori, dd)
print('datas_backward_ratio', datas_backward_ratio)

#前复权
datas_forward = process_forward(datas_ori, dd)
print('datas_forward', datas_forward)

#后复权
datas_backward = process_backward(datas_ori, dd)
print('datas_backward', datas_backward)


```

###### #根据商品期货期权代码获取对应的商品期货合约代码

```python
from xtquant import xtdata

def get_option_underline_code(code:str) -> str:
    """
    注意：该函数不适用于股指期货期权与ETF期权
    Todo: 根据商品期权代码获取对应的具体商品期货合约
    Args:
        code:str 期权代码
    Return:
        对应的期货合约代码
    """
    Exchange_dict = {
        "SHFE":"SF",
        "CZCE":"ZF",
        "DCE":"DF",
        "INE":"INE",
        "GFEX":"GF"
    }
    
    if code.split(".")[-1] not in [v for k,v in Exchange_dict.items()]:
        raise KeyError("此函数不支持该交易所合约")
    info = xtdata.get_option_detail_data(code)
    underline_code = info["OptUndlCode"] + "." + Exchange_dict[info["OptUndlMarket"]]

    return underline_code

if __name__ == "__main__":

    symbol_code = get_option_underline_code('sc2403C465.INE') # 获取期权合约'sc2403C465.INE'对应的期货合约代码
    print(symbol_code)


```

```python
'sc2403.INE'

```

###### #根据指数代码，返回对应的期货合约

```python

from xtquant import xtdata
import re

def get_financial_futures_code_from_index(index_code:str) -> list:
    """
    ToDo:传入指数代码，返回对应的期货合约（当前）
    Args:
        index_code:指数代码，如"000300.SH","000905.SH"
    Retuen:
        list: 对应期货合约列表
    """
    financial_futures = xtdata.get_stock_list_in_sector("中金所")
    future_list = []
    pattern = r'^[a-zA-Z]{1,2}\d{3,4}\.[A-Z]{2}$'
    for i in financial_futures:
        
        if re.match(pattern,i):
            future_list.append(i)
    ls = []
    for i in future_list:
        _info = xtdata._get_instrument_detail(i)
        _index_code = _info["ExtendInfo"]['OptUndlCode'] + "." + _info["ExtendInfo"]['OptUndlMarket']
        if _index_code == index_code:
            ls.append(i)
    return ls

if __name__ == "__main__":
    ls = get_financial_futures_code_from_index("000905.SH")
    print(ls)


```

```python
['IC2402.IF', 'IC2403.IF', 'IC2406.IF', 'IC2409.IF']

```

###### #高频因子数据共享

```python
#coding:utf-8


import xtquant.invadv as xtia



remote_host = '115.231.218.7'
remote_port = 55300
user_name = '授权账号'
password = '授权账号对应密码'

#### 连接云服务
api = xtia.InvAdv()
api.set_remote_addr(remote_host, remote_port)
#### 这是总用户  负责上传篮子
api.set_user(user_name, password)
api.connect()

#### 可用板块列表
ret_sector_dict = api.get_block_list()
print(f'支持的板块列表:{ret_sector_dict}')

new_dict = {v: k for k, v in ret_sector_dict.items()}
#### 创建新的板块
fp_name = '测试投顾C'
if fp_name not in new_dict:
    api.create_block(fp_name)
    print(f'创建{fp_name}表')

#### 板块对应代码
codes = {'002594.SZ': 0.009, '300750.SZ': 0.007, '688001.SH': 0.1, '000001.SZ':0.2, '300751.SZ':0.3}

#### 获取最新的板块
ret_sector_dict = api.get_block_list()
print(f'支持的板块列表:{ret_sector_dict}')


#### 板块权限的设置
for k_msg_id, v in ret_sector_dict.items():
    write_codes = []
    if v == fp_name:
        for code, value in codes.items():
            # code = int(code)
            # if 700000 > code >= 600000:
            #     code = f'{code}.SH'
            # else:
            #     code = '{}.SZ'.format(str(code).rjust(6, '0'))
            write_codes.append(f'{code}|{value}')
        # 上传代码
        api.push_block(k_msg_id, write_codes)

        print(f'表:{fp_name} id:{k_msg_id} {write_codes}')
        print(f'上传结束!')


print('====end====')



```

```python
#coding:utf-8
import time
import json
import os
import xtquant.invadv as xtia


api = xtia.InvAdv()

api.set_remote_addr('115.231.218.7', 55300)
api.set_user('授权账号', '授权账号对应密码')
api.connect()
ret_sector_dict = api.get_block_list()
print(ret_sector_dict)

buy_cur_ji_json_path = r'C:\Users\admin\Desktop\测试'


while 1:
    # if time.strftime('%H%M%S') > '150000' or time.strftime('%H%M%S') < '091430':
    if 1:
        ret_sector_dict = api.get_block_list()
        for mid, v in ret_sector_dict.items():
            # 是否更新
            sector_gt_list = []
            if v not in ['CESHI2', '新建共享板块3', 'B投顾', '测试投顾信号', '测试投顾信号A']:
                try:
                    if api.check_outdated(mid):
                        basket_list = api.pull_block(mid)
                        print(basket_list)
                        if basket_list == []:
                            continue
                        print(f'板块:{v} 有新的更新, 更新板块!')
                        for s in basket_list:
                            sector_gt_list.append(s[:9])
                        print(f'更新板块:{v} 长度:{len(basket_list)} 内容:{sector_gt_list}')
                        # with open(buy_cur_ji_json_path + os.sep + f'{v}_板块.json', 'w',
                        #           encoding='utf-8') as f:
                        #     json.dump({'选股': sector_gt_list}, f, ensure_ascii=False, indent=4)
                except:
                    pass
    time.sleep(5)




```

##### #交易示例

###### #简单买卖各一笔示例

需要调整的参数：

```python
#### coding:utf-8
import time, datetime, traceback, sys
from xtquant import xtdata
from xtquant.xttrader import XtQuantTrader, XtQuantTraderCallback
from xtquant.xttype import StockAccount
from xtquant import xtconstant


#### 定义一个类 创建类的实例 作为状态的容器
class _a():
    pass


A = _a()
A.bought_list = []
A.hsa = xtdata.get_stock_list_in_sector('沪深A股')


def interact():
    """执行后进入repl模式"""
    import code
    code.InteractiveConsole(locals=globals()).interact()


xtdata.download_sector_data()



class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_disconnected(self):
        """
        连接断开
        :return:
        """
        print(datetime.datetime.now(), '连接断开回调')

    def on_stock_order(self, order):
        """
        委托回报推送
        :param order: XtOrder对象
        :return:
        """
        print(datetime.datetime.now(), '委托回调 投资备注', order.order_remark)

    def on_stock_trade(self, trade):
        """
        成交变动推送
        :param trade: XtTrade对象
        :return:
        """
        print(datetime.datetime.now(), '成交回调', trade.order_remark, f"委托方向(48买 49卖) {trade.offset_flag} 成交价格 {trade.traded_price} 成交数量 {trade.traded_volume}")

    def on_order_error(self, order_error):
        """
        委托失败推送
        :param order_error:XtOrderError 对象
        :return:
        """
        # print("on order_error callback")
        # print(order_error.order_id, order_error.error_id, order_error.error_msg)
        print(f"委托报错回调 {order_error.order_remark} {order_error.error_msg}")

    def on_cancel_error(self, cancel_error):
        """
        撤单失败推送
        :param cancel_error: XtCancelError 对象
        :return:
        """
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)

    def on_order_stock_async_response(self, response):
        """
        异步下单回报推送
        :param response: XtOrderResponse 对象
        :return:
        """
        print(f"异步委托回调 投资备注: {response.order_remark}")

    def on_cancel_order_stock_async_response(self, response):
        """
        :param response: XtCancelOrderResponse 对象
        :return:
        """
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)

    def on_account_status(self, status):
        """
        :param response: XtAccountStatus 对象
        :return:
        """
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)


if __name__ == '__main__':
    print("start")
    # 指定客户端所在路径, 券商端指定到 userdata_mini文件夹
    # 注意：如果是连接投研端进行交易，文件目录需要指定到f"{安装目录}\userdata"
    path = r'D:\qmt\投研\迅投极速交易终端睿智融科版\userdata'
    # 生成session id 整数类型 同时运行的策略不能重复
    session_id = int(time.time())
    xt_trader = XtQuantTrader(path, session_id)
    # 开启主动请求接口的专用线程 开启后在on_stock_xxx回调函数里调用XtQuantTrader.query_xxx函数不会卡住回调线程，但是查询和推送的数据在时序上会变得不确定
    # 详见: http://docs.thinktrader.net/vip/pages/ee0e9b/#开启主动请求接口的专用线程
    # xt_trader.set_relaxed_response_order_enabled(True)

    # 创建资金账号为 800068 的证券账号对象 股票账号为STOCK 信用CREDIT 期货FUTURE
    acc = StockAccount('2000128', 'STOCK')
    # 创建交易回调类对象，并声明接收回调
    callback = MyXtQuantTraderCallback()
    xt_trader.register_callback(callback)
    # 启动交易线程
    xt_trader.start()
    # 建立交易连接，返回0表示连接成功
    connect_result = xt_trader.connect()
    print('建立交易连接，返回0表示连接成功', connect_result)
    # 对交易回调进行订阅，订阅后可以收到交易主推，返回0表示订阅成功
    subscribe_result = xt_trader.subscribe(acc)
    print('对交易回调进行订阅，订阅后可以收到交易主推，返回0表示订阅成功', subscribe_result)
    #取账号信息
    account_info = xt_trader.query_stock_asset(acc)
    #取可用资金
    available_cash = account_info.m_dCash

    print(acc.account_id, '可用资金', available_cash)
    #查账号持仓
    positions = xt_trader.query_stock_positions(acc)
    #取各品种 总持仓 可用持仓
    position_total_dict = {i.stock_code : i.m_nVolume for i in positions}
    position_available_dict = {i.stock_code : i.m_nCanUseVolume for i in positions}
    print(acc.account_id, '持仓字典', position_total_dict)
    print(acc.account_id, '可用持仓字典', position_available_dict)

    #买入 浦发银行 最新价 两万元
    stock = '600000.SH'
    target_amount = 20000
    full_tick = xtdata.get_full_tick([stock])
    print(f"{stock} 全推行情： {full_tick}")
    current_price = full_tick[stock]['lastPrice']
    #买入金额 取目标金额 与 可用金额中较小的
    buy_amount = min(target_amount, available_cash)
    #买入数量 取整为100的整数倍
    buy_vol = int(buy_amount / current_price / 100) * 100
    print(f"当前可用资金 {available_cash} 目标买入金额 {target_amount} 买入股数 {buy_vol}股")
    async_seq = xt_trader.order_stock_async(acc, stock, xtconstant.STOCK_BUY, buy_vol, xtconstant.FIX_PRICE, current_price,
                                            'strategy_name', stock)

    #卖出 500股
    stock = '513130.SH'
    #目标数量
    target_vol = 500
    #可用数量
    available_vol = position_available_dict[stock] if stock in position_available_dict else 0
    #卖出量取目标量与可用量中较小的
    sell_vol = min(target_vol, available_vol)
    print(f"{stock} 目标卖出量 {target_vol} 可用数量 {available_vol} 卖出 {sell_vol}股")
    if sell_vol > 0:
        async_seq = xt_trader.order_stock_async(acc, stock, xtconstant.STOCK_SELL, sell_vol, xtconstant.LATEST_PRICE,
                                                -1,
                                                'strategy_name', stock)
    print(f"下单完成 等待回调")
    # 阻塞主线程退出
    xt_trader.run_forever()
    # 如果使用vscode pycharm等本地编辑器 可以进入交互模式 方便调试 （把上一行的run_forever注释掉 否则不会执行到这里）
    interact()



```

###### #单股订阅实盘示例

需要调整的参数：

```python
#### coding:utf-8
import time, datetime, traceback, sys
from xtquant import xtdata
from xtquant.xttrader import XtQuantTrader, XtQuantTraderCallback
from xtquant.xttype import StockAccount
from xtquant import xtconstant


#### 定义一个类 创建类的实例 作为状态的容器
class _a():
    pass


A = _a()
A.bought_list = []
A.hsa = xtdata.get_stock_list_in_sector('沪深A股')


def interact():
    """执行后进入repl模式"""
    import code
    code.InteractiveConsole(locals=globals()).interact()


xtdata.download_sector_data()


def f(data):
    print(data)
    now = datetime.datetime.now()
    for stock in data:
        if stock not in A.hsa:
            continue
        cuurent_price = data[stock][0]['close']
        pre_price = data[stock][0]['preClose']
        ratio = cuurent_price / pre_price - 1 if pre_price > 0 else 0
        if ratio > 0.09 and stock not in A.bought_list:
            print(f"{now} 最新价 买入 {stock} 100股")
            async_seq = xt_trader.order_stock_async(acc, stock, xtconstant.STOCK_BUY, 100, xtconstant.LATEST_PRICE, -1,
                                                    'strategy_name', stock)
            A.bought_list.append(stock)


class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_disconnected(self):
        """
        连接断开
        :return:
        """
        print(datetime.datetime.now(), '连接断开回调')

    def on_stock_order(self, order):
        """
        委托回报推送
        :param order: XtOrder对象
        :return:
        """
        print(datetime.datetime.now(), '委托回调', order.order_remark)

    def on_stock_trade(self, trade):
        """
        成交变动推送
        :param trade: XtTrade对象
        :return:
        """
        print(datetime.datetime.now(), '成交回调', trade.order_remark)

    def on_order_error(self, order_error):
        """
        委托失败推送
        :param order_error:XtOrderError 对象
        :return:
        """
        # print("on order_error callback")
        # print(order_error.order_id, order_error.error_id, order_error.error_msg)
        print(f"委托报错回调 {order_error.order_remark} {order_error.error_msg}")

    def on_cancel_error(self, cancel_error):
        """
        撤单失败推送
        :param cancel_error: XtCancelError 对象
        :return:
        """
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)

    def on_order_stock_async_response(self, response):
        """
        异步下单回报推送
        :param response: XtOrderResponse 对象
        :return:
        """
        print(f"异步委托回调 {response.order_remark}")

    def on_cancel_order_stock_async_response(self, response):
        """
        :param response: XtCancelOrderResponse 对象
        :return:
        """
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)

    def on_account_status(self, status):
        """
        :param response: XtAccountStatus 对象
        :return:
        """
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)


if __name__ == '__main__':
    print("start")
    # 指定客户端所在路径, 券商端指定到 userdata_mini文件夹
    # 注意：如果是连接投研端进行交易，文件目录需要指定到f"{安装目录}\userdata"
    path = r'D:\qmt\投研\迅投极速交易终端睿智融科版\userdata'
    # 生成session id 整数类型 同时运行的策略不能重复
    session_id = int(time.time())
    xt_trader = XtQuantTrader(path, session_id)
    # 开启主动请求接口的专用线程 开启后在on_stock_xxx回调函数里调用XtQuantTrader.query_xxx函数不会卡住回调线程，但是查询和推送的数据在时序上会变得不确定
    # 详见: http://docs.thinktrader.net/vip/pages/ee0e9b/#开启主动请求接口的专用线程
    # xt_trader.set_relaxed_response_order_enabled(True)

    # 创建资金账号为 800068 的证券账号对象 股票账号为STOCK 信用CREDIT 期货FUTURE
    acc = StockAccount('2000128', 'STOCK')
    # 创建交易回调类对象，并声明接收回调
    callback = MyXtQuantTraderCallback()
    xt_trader.register_callback(callback)
    # 启动交易线程
    xt_trader.start()
    # 建立交易连接，返回0表示连接成功
    connect_result = xt_trader.connect()
    print('建立交易连接，返回0表示连接成功', connect_result)
    # 对交易回调进行订阅，订阅后可以收到交易主推，返回0表示订阅成功
    subscribe_result = xt_trader.subscribe(acc)
    print('对交易回调进行订阅，订阅后可以收到交易主推，返回0表示订阅成功', subscribe_result)

    #订阅的品种列表
    code_list = ['600000.SH', '000001.SZ']

    for code in code_list:
        xtdata.subscribe_quote(code, '1d', callback = f)

    # 阻塞主线程退出
    xt_trader.run_forever()
    # 如果使用vscode pycharm等本地编辑器 可以进入交互模式 方便调试 （把上一行的run_forever注释掉 否则不会执行到这里）
    interact()



```

###### #全推订阅实盘示例

本示例用于展示如何订阅上海及深圳市场全推，对于沪深A股品种策略进行判断当前涨幅超过 9 个点的买入 200 股

需要调整的参数：

注意

本策略只用于提供策略写法及参考，若您直接进行实盘下单，造成损失本网站不负担责任。

```python
#coding:utf-8
import time, datetime, traceback, sys
from xtquant import xtdata
from xtquant.xttrader import XtQuantTrader, XtQuantTraderCallback
from xtquant.xttype import StockAccount
from xtquant import xtconstant

#定义一个类 创建类的实例 作为状态的容器
class _a():
    pass
A = _a()
A.bought_list = []
A.hsa = xtdata.get_stock_list_in_sector('沪深A股')

def interact():
    """执行后进入repl模式"""
    import code
    code.InteractiveConsole(locals=globals()).interact()
xtdata.download_sector_data()

def f(data):
    now = datetime.datetime.now()
    for stock in data:
        if stock not in A.hsa:
            continue
        cuurent_price = data[stock][0]['lastPrice']
        pre_price = data[stock][0]['lastClose']
        ratio = cuurent_price / pre_price - 1 if pre_price > 0 else 0
        if ratio > 0.09 and stock not in A.bought_list:
            print(f"{now} 最新价 买入 {stock} 200股")
            async_seq = xt_trader.order_stock_async(acc, stock, xtconstant.STOCK_BUY, 200, xtconstant.LATEST_PRICE, -1, 'strategy_name', stock)
            A.bought_list.append(stock)
    
class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_disconnected(self):
        """
        连接断开
        :return:
        """
        print(datetime.datetime.now(),'连接断开回调')

    def on_stock_order(self, order):
        """
        委托回报推送
        :param order: XtOrder对象
        :return:
        """
        print(datetime.datetime.now(), '委托回调', order.order_remark)


    def on_stock_trade(self, trade):
        """
        成交变动推送
        :param trade: XtTrade对象
        :return:
        """
        print(datetime.datetime.now(), '成交回调', trade.order_remark)


    def on_order_error(self, order_error):
        """
        委托失败推送
        :param order_error:XtOrderError 对象
        :return:
        """
        # print("on order_error callback")
        # print(order_error.order_id, order_error.error_id, order_error.error_msg)
        print(f"委托报错回调 {order_error.order_remark} {order_error.error_msg}")

    def on_cancel_error(self, cancel_error):
        """
        撤单失败推送
        :param cancel_error: XtCancelError 对象
        :return:
        """
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)

    def on_order_stock_async_response(self, response):
        """
        异步下单回报推送
        :param response: XtOrderResponse 对象
        :return:
        """
        print(f"异步委托回调 {response.order_remark}")

    def on_cancel_order_stock_async_response(self, response):
        """
        :param response: XtCancelOrderResponse 对象
        :return:
        """
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)

    def on_account_status(self, status):
        """
        :param response: XtAccountStatus 对象
        :return:
        """
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)


if __name__ == '__main__':
    print("start")
    #指定客户端所在路径,
    # 注意：如果是连接投研端进行交易，文件目录需要指定到f"{安装目录}\userdata"
    path = r'D:\qmt\sp3\迅投极速交易终端 睿智融科版\userdata_mini'
    # 生成session id 整数类型 同时运行的策略不能重复
    session_id = int(time.time())
    xt_trader = XtQuantTrader(path, session_id)
    # 开启主动请求接口的专用线程 开启后在on_stock_xxx回调函数里调用XtQuantTrader.query_xxx函数不会卡住回调线程，但是查询和推送的数据在时序上会变得不确定
    # 详见: http://docs.thinktrader.net/vip/pages/ee0e9b/#开启主动请求接口的专用线程
    # xt_trader.set_relaxed_response_order_enabled(True)

    # 创建资金账号为 800068 的证券账号对象
    acc = StockAccount('800068', 'STOCK')
    # 创建交易回调类对象，并声明接收回调
    callback = MyXtQuantTraderCallback()
    xt_trader.register_callback(callback)
    # 启动交易线程
    xt_trader.start()
    # 建立交易连接，返回0表示连接成功
    connect_result = xt_trader.connect()
    print('建立交易连接，返回0表示连接成功', connect_result)
    # 对交易回调进行订阅，订阅后可以收到交易主推，返回0表示订阅成功
    subscribe_result = xt_trader.subscribe(acc)
    print('对交易回调进行订阅，订阅后可以收到交易主推，返回0表示订阅成功', subscribe_result)

    #这一行是注册全推回调函数 包括下单判断 安全起见处于注释状态 确认理解效果后再放开
    # xtdata.subscribe_whole_quote(["SH", "SZ"], callback=f)
    # 阻塞主线程退出
    xt_trader.run_forever()
    # 如果使用vscode pycharm等本地编辑器 可以进入交互模式 方便调试 （把上一行的run_forever注释掉 否则不会执行到这里）
    interact()

```

###### #定时判断实盘示例

```python
#### coding:utf-8
import time, datetime, traceback, sys
from xtquant import xtdata
from xtquant.xttrader import XtQuantTrader, XtQuantTraderCallback
from xtquant.xttype import StockAccount
from xtquant import xtconstant


#### 定义一个类 创建类的实例 作为状态的容器
class _a():
    pass


A = _a()
A.bought_list = []
A.hsa = xtdata.get_stock_list_in_sector('沪深A股')


def interact():
    """执行后进入repl模式"""
    import code
    code.InteractiveConsole(locals=globals()).interact()


xtdata.download_sector_data()


def f(data):
    now = datetime.datetime.now()
    # print(data)
    for stock in data:
        if stock not in A.hsa:
            continue
        cuurent_price = data[stock].iloc[-1, 0]
        pre_price = data[stock].iloc[-2, 0]
        ratio = cuurent_price / pre_price - 1 if pre_price > 0 else 0
        if ratio > 0.09 and stock not in A.bought_list:
            print(f"{now} 最新价 买入 {stock} 100股")
            async_seq = xt_trader.order_stock_async(acc, stock, xtconstant.STOCK_BUY, 100, xtconstant.LATEST_PRICE, -1,
                                                    'strategy_name', stock)
            A.bought_list.append(stock)


class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_disconnected(self):
        """
        连接断开
        :return:
        """
        print(datetime.datetime.now(), '连接断开回调')

    def on_stock_order(self, order):
        """
        委托回报推送
        :param order: XtOrder对象
        :return:
        """
        print(datetime.datetime.now(), '委托回调', order.order_remark)

    def on_stock_trade(self, trade):
        """
        成交变动推送
        :param trade: XtTrade对象
        :return:
        """
        print(datetime.datetime.now(), '成交回调', trade.order_remark)

    def on_order_error(self, order_error):
        """
        委托失败推送
        :param order_error:XtOrderError 对象
        :return:
        """
        # print("on order_error callback")
        # print(order_error.order_id, order_error.error_id, order_error.error_msg)
        print(f"委托报错回调 {order_error.order_remark} {order_error.error_msg}")

    def on_cancel_error(self, cancel_error):
        """
        撤单失败推送
        :param cancel_error: XtCancelError 对象
        :return:
        """
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)

    def on_order_stock_async_response(self, response):
        """
        异步下单回报推送
        :param response: XtOrderResponse 对象
        :return:
        """
        print(f"异步委托回调 {response.order_remark}")

    def on_cancel_order_stock_async_response(self, response):
        """
        :param response: XtCancelOrderResponse 对象
        :return:
        """
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)

    def on_account_status(self, status):
        """
        :param response: XtAccountStatus 对象
        :return:
        """
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)


if __name__ == '__main__':
    print("start")
    # 指定客户端所在路径, 券商端指定到 userdata_mini文件夹
    # 注意：如果是连接投研端进行交易，文件目录需要指定到f"{安装目录}\userdata"
    path = r'D:\qmt\投研\迅投极速交易终端睿智融科版\userdata'
    # 生成session id 整数类型 同时运行的策略不能重复
    session_id = int(time.time())
    xt_trader = XtQuantTrader(path, session_id)
    # 开启主动请求接口的专用线程 开启后在on_stock_xxx回调函数里调用XtQuantTrader.query_xxx函数不会卡住回调线程，但是查询和推送的数据在时序上会变得不确定
    # 详见: http://docs.thinktrader.net/vip/pages/ee0e9b/#开启主动请求接口的专用线程
    # xt_trader.set_relaxed_response_order_enabled(True)

    # 创建资金账号为 800068 的证券账号对象 股票账号为STOCK 信用CREDIT 期货FUTURE
    acc = StockAccount('2000128', 'STOCK')
    # 创建交易回调类对象，并声明接收回调
    callback = MyXtQuantTraderCallback()
    xt_trader.register_callback(callback)
    # 启动交易线程
    xt_trader.start()
    # 建立交易连接，返回0表示连接成功
    connect_result = xt_trader.connect()
    print('建立交易连接，返回0表示连接成功', connect_result)
    # 对交易回调进行订阅，订阅后可以收到交易主推，返回0表示订阅成功
    subscribe_result = xt_trader.subscribe(acc)
    print('对交易回调进行订阅，订阅后可以收到交易主推，返回0表示订阅成功', subscribe_result)

    #订阅的品种列表
    code_list = ['600000.SH', '000001.SZ']
    #遍历品种 下载历史k线 订阅当日行情
    for code in code_list:
        xtdata.download_history_data(code, period='1d', start_time='20200101')
        xtdata.subscribe_quote(code, '1d', callback = None)

    while True:
        now = datetime.datetime.now()
        now_time = now.strftime('%H%M%S')
        if not '093000' <= now_time < '150000':
            print(f"{now} 非交易时间 循环退出")
            break
        #取k线数据
        data = xtdata.get_market_data_ex(['close'], code_list, period= '1d', start_time= '20240101')
        #判断交易
        f(data)
        #每次循环 睡眠三秒后继续
        time.sleep(3)


    # 阻塞主线程退出
    xt_trader.run_forever()
    # 如果使用vscode pycharm等本地编辑器 可以进入交互模式 方便调试 （把上一行的run_forever注释掉 否则不会执行到这里）
    interact()


```

###### #交易接口重连

该示例演示交易连接断开时重连的代码处理。

提示

```python

#本文用一个均线策略演示交易连接断开时怎么处理交易接口重连
#### 策略本身不严谨，不能作为实盘策略或者参考策略，本策略仅是演示重连用法
import time
from xtquant.xttrader import XtQuantTrader, XtQuantTraderCallback
from xtquant.xttype import StockAccount
from xtquant import xtconstant
from xtquant import xtdata


class MyXtQuantTraderCallback(XtQuantTraderCallback):
    # 更多说明见 http://dict.thinktrader.net/nativeApi/xttrader.html?id=I3DJ97#%E5%A7%94%E6%89%98xtorder
    def on_disconnected(self):
        """
        连接断开
        :return:
        """
        print("connection lost, 交易接口断开，即将重连")
        global xt_trader
        xt_trader = None
    
    def on_stock_order(self, order):
        print(f'委托回报: 股票代码:{order.stock_code} 账号:{order.account_id}, 订单编号:{order.order_id} 柜台合同编号:{order.order_sysid} \
            委托状态:{order.order_status} 成交数量:{order.order_status} 委托数量:{order.order_volume} 已成数量：{order.traded_volume}')
        
    def on_stock_trade(self, trade):
        print(f'成交回报: 股票代码:{trade.stock_code} 账号:{trade.account_id}, 订单编号:{trade.order_id} 柜台合同编号:{trade.order_sysid} \
            成交编号:{trade.traded_id} 成交数量:{trade.traded_volume} 委托数量:{trade.direction} ')

    def on_order_error(self, order_error):
        print(f"报单失败： 订单编号：{order_error.order_id} 下单失败具体信息:{order_error.error_msg} 委托备注:{order_error.order_remark}")

    def on_cancel_error(self, cancel_error):
        print(f"撤单失败: 订单编号：{cancel_error.order_id} 失败具体信息:{cancel_error.error_msg} 市场：{cancel_error.market}")

    def on_order_stock_async_response(self, response):
        print(f"异步下单的请求序号:{response.seq}, 订单编号：{response.order_id} ")

    def on_account_status(self, status):
        print(f"账号状态发生变化， 账号:{status.account_id} 最新状态：{status.status}")

def create_trader(xt_acc,path, session_id):
    trader = XtQuantTrader(path, session_id,callback=MyXtQuantTraderCallback())
    trader.start()
    connect_result = trader.connect()
    trader.subscribe(xt_acc)
    return trader if connect_result == 0 else None


def try_connect(xt_acc,path):
    session_id_range = [i for i in range(100, 120)]

    import random
    random.shuffle(session_id_range)

    # 遍历尝试session_id列表尝试连接
    for session_id in session_id_range:
        trader = create_trader(xt_acc,path, session_id)
        if trader:
            print('连接成功，session_id:{}', session_id)
            return trader
        else:
            print('连接失败，session_id:{}，继续尝试下一个id', session_id)
            continue

    print('所有id都尝试后仍失败，放弃连接')
    return None


def get_xttrader(xt_acc,path):
    global xt_trader
    if xt_trader is None:
        xt_trader = try_connect(xt_acc,path)
    return xt_trader


if __name__ == "__main__":

    # 注意实际连接XtQuantTrader时不要写类似while True 这种无限循环的尝试，因为每次连接都会用session_id创建一个对接文件，这样就会占满硬盘导致电脑运行异常
    # 要控制session_id在有限的范围内尝试，这里提供10个session_id供重连尝试
    # 当所有session_id都尝试后，程序会抛出异常。实际使用过程中当session_id用完时，可以增加邮件等通知方式提醒人工处理 

    #指定客户端所在路径
    path = 'E:\qmt\\userdata_mini'
    xt_trader = None
    xt_acc = StockAccount('2000204')
    xt_trader = get_xttrader(xt_acc,path)
    if not xt_trader:
        raise Exception('交易接口连接失败')
    print('交易接口连接成功， 策略开始')

    stock = '513050.SH'
    xtdata.subscribe_quote(stock, '5m','','',count=-1)
    time.sleep(1)
    order_record = []
    while '093000'<=time.strftime('%H%M%S')<'150000':
        time.sleep(3)
        xt_trader = get_xttrader(xt_acc,path)
        
        price = xtdata.get_market_data_ex(['close'],[stock],period='5m',)[stock]
        #计算均线
        ma5 = price['close'].rolling(5).mean()
        ma10 = price['close'].rolling(10).mean()

        if ma5.iloc[-1]>ma5.iloc[-10]:
            t = price.index[-1]
            order_flag = (t, '买')
            if order_flag not in order_record: #防止重复下单
                print(f'发起买入 {stock}  k线时间:{t}')
                
                # 用最新价买100股
                xt_trader.order_stock_async(xt_acc, stock, xtconstant.STOCK_BUY,100,xtconstant.LATEST_PRICE,0)
                order_record.append(order_flag)
        elif ma5.iloc[-1]<ma5[-10]:
            t = price.index[-1]
            order_flag = (t, '卖')
            if order_flag not in order_record: #防止重复下单
                print(f'发起卖出 {stock} k线时间:{t}')
                # 用最新价买100股
                xt_trader.order_stock_async(xt_acc, stock, xtconstant.STOCK_SELL,100,xtconstant.LATEST_PRICE,0)
                
                order_record.append(order_flag)



```

###### #指定session id范围连接交易

该示例演示指定session重试连接次数的代码处理。

```python

#coding:utf-8

def connect(path, session):
    from xtquant import xttrader

    trader = xttrader.XtQuantTrader(path, session)
    trader.start()

    connect_result = trader.connect()
    return trader if connect_result == 0 else None


def try_connect_range():
    # 随机 session_id 的待尝试列表
    # 100以内的id保留
    ids = [i for i in range(100, 200)]

    import random
    random.shuffle(ids)

    # 要连接到的对接路径
    path = r'userdata_mini'

    # 遍历id列表尝试连接
    for session_id in ids:
        print(f'尝试id:{session_id}')
        trader = connect(path, session_id)

        if trader:
            print('连接成功')
            return trader
        else:
            print('连接失败，继续尝试下一个id')
            continue

    # 所有id都尝试后仍失败，放弃连接
    raise Exception('XtQuantTrader 连接失败,请重试')


try:
    trader = try_connect_range()
except Exception as e:
    import traceback
    print(e, traceback.format_exc())


import time
while True:
    print('.', end = '')
    time.sleep(2)





```

###### #信用账号执行还款

本示例用于展示如何使用xtquant库对信用账号执行还款的操作

提示

本策略只用于提供策略写法及参考，若您直接进行实盘下单，造成损失本网站不负担责任。

```python
#coding=utf-8
from xtquant.xttrader import XtQuantTrader, XtQuantTraderCallback
from xtquant.xttype import StockAccount
from xtquant import xtconstant

#### 修改参数
#### path为mini qmt客户端安装目录下userdata_mini路径
path = 'E:\\qmt\\userdata_mini'
#### session_id为会话编号，策略使用方对于不同的Python策略需要使用不同的会话编号
session_id = 1234567
repay_money = 1000.51  # 元，需要执行还款的金额

class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_disconnected(self):
        """
        连接断开
        :return:
        """
        print("connection lost")
    def on_stock_order(self, order):
        """
        委托回报推送
        :param order: XtOrder对象
        :return:
        """
        print("on order callback:")
        print(order.stock_code, order.order_status, order.order_sysid)
    def on_stock_asset(self, asset):
        """
        资金变动推送
        :param asset: XtAsset对象
        :return:
        """
        print("on asset callback")
        print(asset.account_id, asset.cash, asset.total_asset)
    def on_stock_trade(self, trade):
        """
        成交变动推送
        :param trade: XtTrade对象
        :return:
        """
        print("on trade callback")
        print(trade.account_id, trade.stock_code, trade.order_id)
    def on_order_error(self, order_error):
        """
        委托失败推送
        :param order_error:XtOrderError 对象
        :return:
        """
        print("on order_error callback")
        print(order_error.order_id, order_error.error_id, order_error.error_msg)
    def on_cancel_error(self, cancel_error):
        """
        撤单失败推送
        :param cancel_error: XtCancelError 对象
        :return:
        """
        print("on cancel_error callback")
        print(cancel_error.order_id, cancel_error.error_id, cancel_error.error_msg)
    def on_order_stock_async_response(self, response):
        """
        异步下单回报推送
        :param response: XtOrderResponse 对象
        :return:
        """
        print("on_order_stock_async_response")
        print(response.account_id, response.order_id, response.seq)
    def on_account_status(self, status):
        """
        :param response: XtAccountStatus 对象
        :return:
        """
        print("on_account_status")
        print(status.account_id, status.account_type, status.status)


if __name__ == "__main__":
    print("demo test")


    xt_trader = XtQuantTrader(path, session_id)
    # 创建资金账号为1000000365的证券账号对象
    acc = StockAccount('200035', 'CREDIT')
    # StockAccount可以用第二个参数指定账号类型，如沪港通传'HUGANGTONG'，深港通传'SHENGANGTONG'
    # acc = StockAccount('1000000365','STOCK')
    # 创建交易回调类对象，并声明接收回调
    callback = MyXtQuantTraderCallback()
    xt_trader.register_callback(callback)
    # 启动交易线程
    xt_trader.start()
    # 建立交易连接，返回0表示连接成功
    connect_result = xt_trader.connect()
    if connect_result != 0:
        import sys
        sys.exit('连接失败，程序即将退出 %d'%connect_result)
    # 对交易回调进行订阅，订阅后可以收到交易主推，返回0表示订阅成功
    subscribe_result = xt_trader.subscribe(acc)
    if subscribe_result != 0:
        print('账号订阅失败 %d'%subscribe_result)
    print(subscribe_result)
    stock_code = '600000.SH'  # 参数占位用，任意股票代码都可以
    volume = 200  # 参数占位用，任意数量
    # 使用指定价下单，接口返回订单编号，后续可以用于撤单操作以及查询委托状态
    fix_result_order_id = xt_trader.order_stock(acc, stock_code, xtconstant.CREDIT_DIRECT_CASH_REPAY, repay_money, xtconstant.FIX_PRICE, -1, 'strategy_name', 'remark')

    # 阻塞线程，接收交易推送
    xt_trader.run_forever()

```

###### #下单后通过回调撤单

```python
import pandas as pd
import numpy as np
import datetime
from xtquant import xtdata,xttrader
from xtquant.xttype import StockAccount
from xtquant import xtconstant
from xtquant.xttrader import XtQuantTraderCallback
import sys
import time


"""
异步下单委托流程为
1.order_stock_async发出委托
2.回调on_order_stock_async_response收到回调信息
3.回调on_stock_order收到委托信息
4.回调cancel_order_stock_sysid_async发出异步撤单指令
5.回调on_cancel_order_stock_async_response收到撤单回调信息
6.回调on_stock_order收到委托信息
"""
strategy_name = "委托撤单测试"

class MyXtQuantTraderCallback(XtQuantTraderCallback):
    # 用于接收回调信息的类
    def on_stock_order(self, order):
        """
        委托回报推送
        :param order: XtOrder对象
        :return:
        """
        # 属性赋值
        account_type = order.account_type  # 账号类型
        account_id = order.account_id  # 资金账号
        stock_code = order.stock_code  # 证券代码，例如"600000.SH"
        order_id = order.order_id  # 订单编号
        order_sysid = order.order_sysid  # 柜台合同编号
        order_time = order.order_time  # 报单时间
        order_type = order.order_type  # 委托类型，参见数据字典
        order_volume = order.order_volume  # 委托数量
        price_type = order.price_type  # 报价类型，该字段在返回时为柜台返回类型，不等价于下单传入的price_type，枚举值不一样功能一样，参见数据字典
        price = order.price  # 委托价格
        traded_volume = order.traded_volume  # 成交数量
        traded_price = order.traded_price  # 成交均价
        order_status = order.order_status  # 委托状态，参见数据字典
        status_msg = order.status_msg  # 委托状态描述，如废单原因
        strategy_name = order.strategy_name  # 策略名称
        order_remark = order.order_remark  # 委托备注
        direction = order.direction  # 多空方向，股票不适用；参见数据字典
        offset_flag = order.offset_flag  # 交易操作，用此字段区分股票买卖，期货开、平仓，期权买卖等；参见数据字典

        # 打印输出
        print(f"""
        =============================
                委托信息
        =============================
        账号类型: {order.account_type}, 
        资金账号: {order.account_id},
        证券代码: {order.stock_code},
        订单编号: {order.order_id}, 
        柜台合同编号: {order.order_sysid},
        报单时间: {order.order_time},
        委托类型: {order.order_type},
        委托数量: {order.order_volume},
        报价类型: {order.price_type},
        委托价格: {order.price},
        成交数量: {order.traded_volume},
        成交均价: {order.traded_price},
        委托状态: {order.order_status},
        委托状态描述: {order.status_msg},
        策略名称: {order.strategy_name},
        委托备注: {order.order_remark},
        多空方向: {order.direction},
        交易操作: {order.offset_flag}
        """)
        if order.strategy_name == strategy_name:
            # 该委托是由本策略发出
            ssid = order.order_sysid
            status = order.order_status
            market = order.stock_code.split(".")[1]
            # print(ssid)
            if ssid and status in [50,55]:
                ## 使用cancel_order_stock_sysid_async时，投研端market参数可以填写为0，券商端按实际情况填写
                print(xt_trade.cancel_order_stock_sysid_async(account,0,ssid))

    def on_stock_trade(self, trade):
        """
        成交变动推送
        :param trade: XtTrade对象
        :return:
        """
        print(datetime.datetime.now(), '成交回调', trade.order_remark,trade.stock_code,trade.traded_volume,trade.offset_flag)

    def on_order_stock_async_response(self, response):
        """
        异步下单回报推送
        :param response: XtOrderResponse 对象
        :return:
        """
        
        print(datetime.datetime.now(),'异步下单编号为：',response.seq)

    def on_cancel_order_stock_async_response(self, response):
        """
        异步撤单回报
        :param response: XtCancelOrderResponse 对象
        :return:
        """
        account_type = response.account_type # 账号类型
        account_id = response.account_id  # 资金账号
        order_id = response.order_id  # 订单编号
        order_sysid = response.order_sysid  # 柜台委托编号
        cancel_result = response.cancel_result  # 撤单结果
        seq = response.seq  # 异步撤单的请求序号

        print(f"""
            ===========================
                   异步撤单回调信息
            ===========================
            账号类型: {response.account_type}, 
            资金账号: {response.account_id},
            订单编号: {response.order_id}, 
            柜台委托编号: {response.order_sysid},
            撤单结果: {response.cancel_result},
            异步撤单的请求序号: {response.seq}""")
        pass


callback = MyXtQuantTraderCallback()
#### 填投研端的期货账号
account = StockAccount("1000024",account_type = "FUTURE")
#### 填写投研端的股票账号
#### account = StockAccount("2000567")
#### 填投研端的userdata路径,miniqmt指定到userdata_mini
xt_trade = xttrader.XtQuantTrader(r"C:\Program Files\测试1\迅投极速交易终端睿智融科版\userdata",int(time.time()))
#### 注册接受回调
xt_trade.register_callback(callback) 
#### 启动交易线程
xt_trade.start()
#### 链接交易
connect_result = xt_trade.connect()
#### 订阅账号信息，接受这个账号的回调，回调是账号维度的
subscribe_result = xt_trade.subscribe(account)
print(subscribe_result)


code = "rb2410.SF"
#### code = "000001.SZ"

tick = xtdata.get_full_tick([code])[code]

last_price = tick["lastPrice"] # 最新价

ask_price = round(tick["askPrice"][0],3) # 卖方1档价
bid_price = round(tick["bidPrice"][4],3) # 买方5档价

symbol_info = xtdata.get_instrument_detail(code)

up_limit = symbol_info["UpStopPrice"]
down_limit = symbol_info["DownStopPrice"]

lots = 1
res_id = xt_trade.order_stock_async(account, code, xtconstant.FUTURE_OPEN_LONG, lots, xtconstant.FIX_PRICE, down_limit, strategy_name, "跌停价/固定手数")


#### lots = 100
#### res_id = xt_trade.order_stock_async(account, code, xtconstant.STOCK_BUY, lots, xtconstant.FIX_PRICE, bid_price, strategy_name, "跌停价/固定手数")


xtdata.run()





```



---

## 数据字典

### #获取期货合约信息

**来源**: [https://dict.thinktrader.net/dictionary/future.html](https://dict.thinktrader.net/dictionary/future.html)



##### #获取期货合约信息

###### #市场简称代码

| 市场 | 市场代码 | 迅投市场代码 |
| --- | --- | --- |
| 上期所 | SHFE | SF |
| 大商所 | DCE | DF |
| 郑商所 | CZCE | ZF |
| 中金所 | CFFEX | IF |
| 能源中心 | INE | INE |
| 广期所 | GFEX | GF |

###### #获取期货交易日历

获取期货交易日历

```python
from xtquant import xtdata
xtdata.get_trading_dates(market, start_time='', end_time='', count=-1)

```

参数

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| market | string | 市场代码 |
| start_time | string | 起始时间（格式：%Y%m%d） |
| end_time | string | 结束时间（格式：%Y%m%d） |
| count | int | 数据个数 (-1代表获取所有日历) |

返回值

示例：

```python
from xtquant import xtdata
date_list = xtdata.get_trading_dates('SF', start_time='', end_time='', count=30)
print(date_list)

```

```python
[1692288000000,
 1692547200000,
 1692633600000,
 1692720000000,
 1692806400000,
 1692892800000,
 1693152000000,
 1693238400000,
 1693324800000,
 1693411200000,
 1693497600000,
 1693756800000,
 1693843200000,
 1693929600000,
 1694016000000,
 1694102400000,
 1694361600000,
 1694448000000,
 1694534400000,
 1694620800000,
 1694707200000,
 1694966400000,
 1695052800000,
 1695139200000,
 1695225600000,
 1695312000000,
 1695571200000,
 1695657600000,
 1695744000000,
 1695830400000]

```

###### #获取当前所有期货代码

提示

需要先下载板块分类信息

```python
from xtquant import xtdata
xtdata.get_stock_list_in_sector(sector_name)

```

参数

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| sector_name | string | 市场代码 |

返回值

list成分股列表，[ code1, code2, ... ]

示例

```python
from xtquant import xtdata
#### 获取上海期货交易所所有标的的代码
SF_list = xtdata.get_stock_list_in_sector("SF")
SF_list = xtdata.get_stock_list_in_sector("上期所期货")

#### 主力合约列表
main_list = xtdata.get_stock_list_in_sector("主力板块")

#### 显示列表返回值的前十个代码
print(SF_list[:10])

print(main_list[:10])

```

```python
['ag00.SHFE', 'ag01.SHFE', 'ag02.SHFE', 'ag03.SHFE', 'ag04.SHFE', 'ag05.SHFE', 'ag06.SHFE', 'ag07.SHFE', 'ag08.SHFE', 'ag09.SHFE']

```

###### #获取合约基础信息

```python
from xtquant import xtdata
xtdata.get_instrument_detail(stock_code)

```

参数

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| stock_code | string | 合约代码 |

返回值

dict数据字典，{ field1 : value1, field2 : value2, ... }，找不到指定合约时返回None

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| ExchangeID | string | 合约市场代码 |
| InstrumentID | string | 合约代码 |
| InstrumentName | string | 合约名称 |
| ProductID | string | 合约的品种ID(期货) |
| ProductName | string | 合约的品种名称(期货) |
| CreateDate | str | 上市日期(期货) |
| OpenDate | str | IPO日期(股票) |
| ExpireDate | int | 退市日或者到期日 |
| PreClose | float | 前收盘价格 |
| SettlementPrice | float | 前结算价格 |
| UpStopPrice | float | 当日涨停价 |
| DownStopPrice | float | 当日跌停价 |
| FloatVolume | float | 流通股本（单位：股） |
| TotalVolume | float | 总股本（单位：股） |
| LongMarginRatio | float | 多头保证金率 |
| ShortMarginRatio | float | 空头保证金率 |
| PriceTick | float | 最小价格变动单位 |
| VolumeMultiple | int | 合约乘数(对期货以外的品种，默认是1) |
| MainContract | int | 主力合约标记，1、2、3分别表示第一主力合约，第二主力合约，第三主力合约 |
| LastVolume | int | 昨日持仓量 |
| InstrumentStatus | int | 合约已停牌日期（停牌第一天值为0，第二天为1，以此类推。注意，正常交易的股票该值也是0） |
| IsTrading | bool | 合约是否可交易 |
| IsRecent | bool | 是否是近月合约 |

示例

```python
from xtquant import xtdata
print(xtdata.get_instrument_detail("rb2401.SF"))

```

```python
{"ExchangeID": "SHFE",
 "InstrumentID": "rb2401",
 "InstrumentName": "螺纹钢2401",
 "ProductID": "rb",
 "ProductName": "",
 "ExchangeCode": None,
 "UniCode": None,
 "CreateDate": "0",
 "OpenDate": "20230117",
 "ExpireDate": 20240115,
 "PreClose": 3682.0,
 "SettlementPrice": 3684.0,
 "UpStopPrice": 3941.0,
 "DownStopPrice": 3426.0,
 "FloatVolume": 0.0,
 "TotalVolume": 0.0,
 "LongMarginRatio": 0.09,
 "ShortMarginRatio": 0.09,
 "PriceTick": 1.0,
 "VolumeMultiple": 10,
 "MainContract": 1,
 "LastVolume": 1767758,
 "InstrumentStatus": 2147483647,
 "IsTrading": True,
 "IsRecent": False,
 "ProductTradeQuota": 0,
 "ContractTradeQuota": 0,
 "ProductOpenInterestQuota": 0,
 "ContractOpenInterestQuota": 176776}

```

###### #获取当前主力合约

```python
xtdata.get_main_contract(code)

```

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| code | str | 品种代码如rb00.SF(螺纹钢连续合约) |

返回值

示例

```python
from xtquant import xtdata
main_symbol = xtdata.get_main_contract('rb00.SF')
print(main_symbol)

```

```python
#### 返回的主力合约代码
"rb2401.SF"

```

###### #获取历史主力合约

#### #内置python

提示

原型

```python
ContextInfo.get_main_contract(codemarket)
ContextInfo.get_main_contract(codemarket,date="")
ContextInfo.get_main_contract(codemarket,startDate="",endDate="")

```

释义

获取当前期货主力合约

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| codemarket | string | 合约和市场，合约格式为品种名加00，如IF00.IF，zn00.SF |
| startDate | string | 开始日期(可以不写),如20180608 |
| endDate | string | 结束日期(可以不写),如20190608 |

返回值

str，合约代码

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	symbol1 = C.get_main_contract('IF00.IF')# 获取当前主力合约

	symbol2 = C.get_main_contract('IF00.IF',"20190101")# 获取指定日期主力合约

	symbol3 = C.get_main_contract('IF00.IF',"20181101","20190101") # 获取时间段内全部主力合约

	print(symbol1, symbol2)
	print("="*10)
	print(symbol3)

```

```python
IF2312
==========
IF1901
==========
1540137600000    IF1811
1545321600000    IF1901
dtype: object

```

#### #原生python

提示

```python
period = "historymaincontract" # 通过指定period参数 从gmd_ex接口获取历史主力合约信息
symbol = "IF00.IF" # 示例合约
xtdata.get_market_data_ex([], [symbol], period=period, start_time='', end_time='', count=-1,dividend_type='none', fill_data=False)

```

参数

其余参数与get_market_data_ex一致

返回值

dict类型数据,其中:

示例

```python
from xtquant import xtdata


symbol = 'IF00.IF' # 合约需要是主连合约
period = "historymaincontract" # period需指定为 "historymaincontract"
#### 下载历史主力合约
xtdata.download_history_data(symbol, period, '', '') # 获取之前需要先下载到本地

his_main_contract = xtdata.get_market_data_ex([],[symbol],period) # 获取数据查看

print(his_main_contract)


```

```python
{'IF00.IF':               time 合约在交易所的代码
 0    1366128000000    IF1304
 1    1366300800000    IF1305
 2    1368633600000    IF1306
 3    1371657600000    IF1307
 4    1374163200000    IF1308
 ..             ...       ...
 130  1694966400000    IF2310
 131  1697731200000    IF2311
 132  1700064000000    IF2312
 133  1702828800000    IF2401
 134  1705593600000    IF2402
 
 [135 rows x 2 columns]}


```

##### #获取期货行情数据

###### #获取行情数据

提示

使用该接口时，需要先订阅实时行情(subscribe_quote)或下载过历史行情(download_history_data)

```python
from xtquant import xtdata

xtdata.get_market_data_ex(field_list=[], stock_list=[], period='1d', start_time='', end_time='', count=-1, dividend_type='none', fill_data=True)

```

参数

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| field | list | 数据字段，详情见下方field字段表 |
| stock_list | list | 合约代码列表 |
| period | str | 数据周期——1m、5m、1d、tick、10m、15m、30m、1h、1w |
| start_time | str | 数据起始时间，格式为 %Y%m%d 或 %Y%m%d%H%M%S，填""为获取历史最早一天 |
| end_time | str | 数据结束时间，格式为 %Y%m%d 或 %Y%m%d%H%M%S ，填""为截止到最新一天 |
| count | int | 数据个数 |
| dividend_type | str | 除权方式 |
| fill_data | bool | 是否填充数据 |

| field | 数据类型 | 含义 |
| --- | --- | --- |
| time | int | 时间 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| close | float | 收盘价 |
| volume | float | 成交量 |
| amount | float | 成交额 |
| settle | float | 今结算 |
| openInterest | float | 持仓量 |
| preClose | float | 前收盘价 |
| suspendFlag | int | 停牌1停牌，0 不停牌 |

| 字段名 | 数据类型 | 含义 |
| --- | --- | --- |
| time | int | 时间戳 |
| stime | string | 时间戳字符串形式 |
| lastPrice | float | 最新价 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| lastClose | float | 前收盘价 |
| amount | float | 成交总额 |
| volume | int | 成交总量（单位：手） |
| pvolume | int | 原始成交总量(未经过股手转换的成交总量)【不推荐使用】 |
| stockStatus | int | 证券状态，期货此数据不来自交易所，是根据行情所属时间段计算的值 |
| openInterest | int | 若是股票，则openInt含义为股票状态，非股票则是持仓量openInt字段说明 |
| transactionNum | float | 成交笔数(期货没有，单独计算) |
| lastSettlementPrice | float | 前结算(股票为0) |
| settlementPrice | float | 今结算(股票为0) |
| askPrice | list[float] | 多档委卖价 |
| askVol | list[int] | 多档委卖量 |
| bidPrice | list[float] | 多档委买价 |
| bidVol | list[int] | 多档委买量 |

返回值

#### #获取日线行情数据

示例

```python
from xtquant import xtdata
xtdata.get_market_data_ex([],['rb2401.SF'],period='1d')

```

```python
#### 返回结果
{'rb2401.SF':                    time    open    high     low   close   volume  \
 20230117  1673884800000  4001.0  4027.0  3973.0  4011.0     1038   
 20230118  1673971200000  4027.0  4051.0  4014.0  4037.0      314   
 20230119  1674057600000  4043.0  4085.0  4043.0  4080.0      352   
 20230120  1674144000000  4075.0  4076.0  4050.0  4070.0      502   
 20230130  1675008000000  4127.0  4157.0  4080.0  4084.0      992   
 ...                 ...     ...     ...     ...     ...      ...   
 20231017  1697472000000  3658.0  3672.0  3637.0  3647.0  1068036   
 20231018  1697558400000  3652.0  3660.0  3605.0  3615.0  1361935   
 20231019  1697644800000  3615.0  3650.0  3595.0  3644.0  1313338   
 20231020  1697731200000  3650.0  3659.0  3601.0  3610.0  1418587   
 20231023  1697990400000  3600.0  3616.0  3558.0  3573.0  1513440   
 
                 amount  settelementPrice  openInterest  preClose  suspendFlag  
 20230117  4.148817e+07            3996.0           573    4061.0            0  
 20230118  1.267393e+07            4036.0           713    4011.0            0  
 20230119  1.431537e+07            4066.0           821    4037.0            0  
 20230120  2.040859e+07            4065.0           944    4080.0            0  
 20230130  4.090941e+07            4123.0          1201    4070.0            0  
 ...                ...               ...           ...       ...          ...  
 20231017  3.900789e+10            3652.0       1870289    3657.0            0  
 20231018  4.950385e+10            3634.0       1951142    3647.0            0  
 20231019  4.759753e+10            3624.0       1886883    3615.0            0  
 20231020  5.149242e+10            3629.0       1880167    3644.0            0  
 20231023  5.423026e+10               0.0       1961524    3610.0            0  
 
 [183 rows x 11 columns]}

```

#### #获取tick行情

示例

```python
from xtquant import xtdata
xtdata.get_market_data_ex([],['rb2401.SF'],period='tick')

```

```python

time	lastPrice	open	high	low	lastClose	amount	volume	pvolume	stockStatus	openInt	lastSettlementPrice	askPrice	bidPrice	askVol	bidVol	settlementPrice	transactionNum
20230925085900	1695603540500	3778.0	3786.0	3787.0	3766.0	3779.0	1.291532e+10	341961	0	0	1651554	3773.0	[3779.0, 3780.0, 3781.0, 3782.0, 3783.0]	[3777.0, 3776.0, 3775.0, 3774.0, 3773.0]	[635, 0, 0, 0, 0]	[138, 0, 0, 0, 0]	0.0	0
20230925090000	1695603600500	3779.0	3786.0	3787.0	3766.0	3779.0	1.296989e+10	343405	0	0	1652373	3773.0	[3780.0, 3781.0, 3782.0, 3783.0, 3784.0]	[3778.0, 3777.0, 3776.0, 3775.0, 3774.0]	[916, 0, 0, 0, 0]	[168, 0, 0, 0, 0]	0.0	0
20230925090001	1695603601000	3780.0	3786.0	3787.0	3766.0	3779.0	1.307600e+10	346211	0	0	1651646	3773.0	[3787.0, 3788.0, 3789.0, 3790.0, 3791.0]	[3779.0, 3778.0, 3777.0, 3776.0, 3775.0]	[420, 0, 0, 0, 0]	[20, 0, 0, 0, 0]	0.0	0
20230925090001	1695603601500	3783.0	3786.0	3787.0	3766.0	3779.0	1.309460e+10	346703	0	0	1651496	3773.0	[3784.0, 3785.0, 3786.0, 3787.0, 3788.0]	[3776.0, 3775.0, 3774.0, 3773.0, 3772.0]	[46, 0, 0, 0, 0]	[89, 0, 0, 0, 0]	0.0	0
20230925090002	1695603602000	3783.0	3786.0	3787.0	3766.0	3779.0	1.312842e+10	347597	0	0	1651258	3773.0	[3784.0, 3785.0, 3786.0, 3787.0, 3788.0]	[3782.0, 3781.0, 3780.0, 3779.0, 3778.0]	[41, 0, 0, 0, 0]	[7, 0, 0, 0, 0]	0.0	0
...	...	...	...	...	...	...	...	...	...	...	...	...	...	...	...	...	...	...
20230928145958	1695884398500	3690.0	3690.0	3717.0	3684.0	3682.0	3.781059e+10	1021634	0	0	1697198	3684.0	[3690.0, 0.0, 0.0, 0.0, 0.0]	[3690.0, 0.0, 0.0, 0.0, 0.0]	[54, 0, 0, 0, 0]	[126, 0, 0, 0, 0]	0.0	0
20230928145959	1695884399000	3690.0	3690.0	3717.0	3684.0	3682.0	3.781148e+10	1021658	0	0	1697179	3684.0	[3690.0, 0.0, 0.0, 0.0, 0.0]	[3690.0, 0.0, 0.0, 0.0, 0.0]	[20, 0, 0, 0, 0]	[112, 0, 0, 0, 0]	0.0	0
20230928145959	1695884399500	3690.0	3690.0	3717.0	3684.0	3682.0	3.781395e+10	1021725	0	0	1697158	3684.0	[3690.0, 0.0, 0.0, 0.0, 0.0]	[3690.0, 0.0, 0.0, 0.0, 0.0]	[20, 0, 0, 0, 0]	[46, 0, 0, 0, 0]	0.0	0
20230928150000	1695884400000	3690.0	3690.0	3717.0	3684.0	3682.0	3.781502e+10	1021754	0	0	1697143	3684.0	[3690.0, 0.0, 0.0, 0.0, 0.0]	[3690.0, 0.0, 0.0, 0.0, 0.0]	[10, 0, 0, 0, 0]	[63, 0, 0, 0, 0]	0.0	0
20230928150000	1695884400500	3690.0	3690.0	3717.0	3684.0	3682.0	3.781502e+10	1021754	0	0	1697143	3684.0	[3690.0, 0.0, 0.0, 0.0, 0.0]	[3690.0, 0.0, 0.0, 0.0, 0.0]	[10, 0, 0, 0, 0]	[63, 0, 0, 0, 0]	3700.0	0
149943 rows × 18 columns

```

#### #获取5档盘口行情

提示

```python
from xtquant import xtdata
import time

symbol_list = ["rb2405.SF","ec2404.INE"] # 五档行情支持上期所，上期能源

period = "l2quote" # 获取5档盘口tick

for symbol in symbol_list:
    xtdata.subscribe_quote(symbol,period = period,count=-1)
time.sleep(1)

data = xtdata.get_market_data_ex(["askPrice","bidPrice"],symbol_list,period = period,count=-1)

print(data)


```

```python

{'ec2404.INE':                                                          askPrice  \
 20240115085900  [2300.0, 2300.2, 2304.0, 2306.0, 2310.0, 0.0, ...   
 20240115090000  [2266.0, 2280.0, 2280.9, 2285.0, 2287.9, 0.0, ...   
 20240115090001  [2261.6000000000004, 2262.0000000000005, 2262....   
 20240115090001  [2253.4, 2253.5, 2253.6, 2254.6, 2255.0, 0.0, ...   
 20240115090002  [2244.6, 2246.6, 2246.7999999999997, 2248.8999...   
 ...                                                           ...   
 20240115140227  [2138.3, 2138.6000000000004, 2138.700000000000...   
 20240115140228  [2138.0, 2138.3, 2138.6000000000004, 2138.7000...   
 20240115140228  [2137.7999999999997, 2137.8999999999996, 2137....   
 20240115140229  [2137.2999999999997, 2137.7999999999997, 2137....   
 20240115140229  [2136.4, 2137.1, 2137.7999999999997, 2137.8999...   
 
                                                          bidPrice  
 20240115085900  [2288.0, 2280.0, 2266.0, 2265.0, 2262.1, 0.0, ...  
 20240115090000  [2222.1, 2222.0, 2220.0, 2219.0, 2216.0, 0.0, ...  
 20240115090001  [2227.0000000000005, 2226.8000000000006, 2226....  
 20240115090001  [2230.2000000000003, 2230.0000000000005, 2229....  
 20240115090002  [2233.2000000000003, 2223.4, 2222.0, 2220.0, 2...  
 ...                                                           ...  
 20240115140227  [2137.1, 2135.2999999999997, 2134.999999999999...  
 20240115140228  [2137.1, 2135.2999999999997, 2134.999999999999...  
 20240115140228  [2137.1, 2135.2999999999997, 2134.999999999999...  
 20240115140229  [2137.1, 2135.2999999999997, 2134.999999999999...  
 20240115140229  [2135.0, 2134.0, 2132.4, 2132.0, 2131.0, 0.0, ...  
 
 [15942 rows x 2 columns],
 'rb2405.SF':                                                          askPrice  \
 20240112205900  [3906.0, 3907.0, 3908.0, 3909.0, 3910.0, 0.0, ...   
 20240112210000  [3904.0, 3905.0, 3906.0, 3907.0, 3908.0, 0.0, ...   
 20240112210001  [3905.0, 3906.0, 3907.0, 3908.0, 3909.0, 0.0, ...   
 20240112210001  [3905.0, 3906.0, 3907.0, 3908.0, 3909.0, 0.0, ...   
 20240112210002  [3905.0, 3906.0, 3907.0, 3908.0, 3909.0, 0.0, ...   
 ...                                                           ...   
 20240115140227  [3911.0, 3912.0, 3913.0, 3914.0, 3915.0, 0.0, ...   
 20240115140227  [3911.0, 3912.0, 3913.0, 3914.0, 3915.0, 0.0, ...   
 20240115140228  [3911.0, 3912.0, 3913.0, 3914.0, 3915.0, 0.0, ...   
 20240115140228  [3911.0, 3912.0, 3913.0, 3914.0, 3915.0, 0.0, ...   
 20240115140229  [3911.0, 3912.0, 3913.0, 3914.0, 3915.0, 0.0, ...   
 
                                                          bidPrice  
 20240112205900  [3905.0, 3904.0, 3903.0, 3902.0, 3901.0, 0.0, ...  
 20240112210000  [3903.0, 3902.0, 3901.0, 3900.0, 3899.0, 0.0, ...  
 20240112210001  [3904.0, 3903.0, 3902.0, 3901.0, 3900.0, 0.0, ...  
 20240112210001  [3904.0, 3903.0, 3902.0, 3901.0, 3900.0, 0.0, ...  
 20240112210002  [3904.0, 3903.0, 3902.0, 3901.0, 3900.0, 0.0, ...  
 ...                                                           ...  
 20240115140227  [3910.0, 3909.0, 3908.0, 3907.0, 3906.0, 0.0, ...  
 20240115140227  [3910.0, 3909.0, 3908.0, 3907.0, 3906.0, 0.0, ...  
 20240115140228  [3910.0, 3909.0, 3908.0, 3907.0, 3906.0, 0.0, ...  
 20240115140228  [3910.0, 3909.0, 3908.0, 3907.0, 3906.0, 0.0, ...  
 20240115140229  [3910.0, 3909.0, 3908.0, 3907.0, 3906.0, 0.0, ...  
 
 [35329 rows x 2 columns]}


```

#### #期货结算价与持仓量

| 字段 | 数据类型 | 含义 |
| --- | --- | --- |
| settelementPrice | float | 结算价 |
| openInterest | float | 持仓量 |
| 示例 |  |  |

```python
from xtquant import xtdata
xtdata.get_market_data_ex(['settelementPrice','openInterest'],['rb2401.SF'],period='1d')


```

```python
{'rb2401.SF':           settelementPrice  openInterest
 20230117            3996.0           573
 20230118            4036.0           713
 20230119            4066.0           821
 20230120            4065.0           944
 20230130            4123.0          1201
 ...                    ...           ...
 20230922            3773.0       1643925
 20230925            3741.0       1710023
 20230926            3697.0       1772900
 20230927            3684.0       1767758
 20230928            3700.0       1697143
 
 [172 rows x 2 columns]}

```

###### #期货仓单

提示

1.该数据通过get_market_data和get_market_data_ex接口获取2.获取数据前需要先用download_history_data下载历史数据3.VIP 权限数据在新窗口打开

参数

返回值

示例

```python
from xtquant import xtdata
#### 下载期货仓单
xtdata.download_history_data('','warehousereceipt','','')
#查询螺纹钢仓单数据
xtdata.get_market_data_ex([],['rb.SF'],period='warehousereceipt')

```

```python
{'rb.SF':                    time warehouse  receipt
 20200102  1577894400000    上港物流共青        0
 20200102  1577894400001      广物物流        0
 20200102  1577894400002      中储无锡        0
 20200102  1577894400003       惠龙港        0
 20200102  1577894400004      金驹物流        0
 ...                 ...       ...      ...
 20230928  1695830400007      鞍钢股份        0
 20230928  1695830400008      沙钢集团        0
 20230928  1695830400009      镔钢集团     4500
 20230928  1695830400010    河钢集团承钢        0
 20230928  1695830400011    河钢集团邯钢        0
 
 [11104 rows x 3 columns]}

```

###### #期货席位

提示

1.该数据通过get_market_data和get_market_data_ex接口获取2.获取数据前需要先用download_history_data下载历史数据3.VIP 权限数据在新窗口打开

参数

返回值

示例

```python
from xtquant import xtdata
#### 下载期货席位
xtdata.download_history_data('','futureholderrank','','')
#查询螺纹钢席位数据,period参数填写'futureholderrank'
print(xtdata.get_market_data_ex([],['rb2401.SF'],period='futureholderrank')['rb2401.SF'])

```

```python
{'rb2401.SF':                    time                                  tradingVolumeRank  \
 20230406  1680710400000  [{'4': '国泰君安', '5': 2400, '6': 382}, {'4': '东证...   
 20230407  1680796800000  [{'4': '中信期货', '5': 2847, '6': 2079}, {'4': '东...   
 20230410  1681056000000  [{'4': '中泰期货', '5': 4791, '6': 4239}, {'4': '东...   
 20230411  1681142400000  [{'4': '东证期货', '5': 4925, '6': 1081}, {'4': '中...   
 20230412  1681228800000  [{'4': '华泰期货', '5': 6743, '6': 5298}, {'4': '浙...   
 ...                 ...                                                ...   
 20230922  1695312000000  [{'4': '东证期货', '5': 363143, '6': -235457}, {'4...   
 20230925  1695571200000  [{'4': '东证期货', '5': 470528, '6': 107385}, {'4'...   
 20230926  1695657600000  [{'4': '东证期货', '5': 427734, '6': -42794}, {'4'...   
 20230927  1695744000000  [{'4': '东证期货', '5': 291031, '6': -136703}, {'4...   
 20230928  1695830400000  [{'4': '东证期货', '5': 323971, '6': 32940}, {'4':...   
 
                                             buyPositionRank  \
 20230406  [{'4': '海证期货', '5': 18021, '6': 11}, {'4': '中泰...   
 20230407  [{'4': '海证期货', '5': 18035, '6': 14}, {'4': '中泰...   
 20230410  [{'4': '海证期货', '5': 18048, '6': 13}, {'4': '中泰...   
 20230411  [{'4': '海证期货', '5': 18048, '6': 0}, {'4': '中泰期...   
 20230412  [{'4': '海证期货', '5': 18083, '6': 35}, {'4': '浙商...   
 ...                                                     ...   
 20230922  [{'4': '国泰君安', '5': 119476, '6': -8964}, {'4':...   
 20230925  [{'4': '国泰君安', '5': 118274, '6': -1202}, {'4':...   
 20230926  [{'4': '国泰君安', '5': 129658, '6': 11384}, {'4':...   
 20230927  [{'4': '国泰君安', '5': 123275, '6': -6383}, {'4':...   
 20230928  [{'4': '国泰君安', '5': 118341, '6': -4934}, {'4':...   
 
                                            sellPositionRank  
 20230406  [{'4': '中泰期货', '5': 13816, '6': 99}, {'4': '光大...  
 20230407  [{'4': '中泰期货', '5': 13695, '6': -121}, {'4': '...  
 20230410  [{'4': '中泰期货', '5': 16135, '6': 2440}, {'4': '...  
 20230411  [{'4': '中泰期货', '5': 15623, '6': -512}, {'4': '...  
 20230412  [{'4': '中泰期货', '5': 15620, '6': -3}, {'4': '财信...  
 ...                                                     ...  
 20230922  [{'4': '国泰君安', '5': 152616, '6': -6835}, {'4':...  
 20230925  [{'4': '国泰君安', '5': 159635, '6': 7019}, {'4': ...  
 20230926  [{'4': '国泰君安', '5': 152998, '6': -6637}, {'4':...  
 20230927  [{'4': '国泰君安', '5': 148873, '6': -4125}, {'4':...  
 20230928  [{'4': '国泰君安', '5': 146983, '6': -1890}, {'4':...  
 
 [121 rows x 4 columns]}

```

###### #现货数据

提示

1.该数据通过get_market_data和get_market_data_ex接口获取2.获取数据前需要先用download_history_data下载历史数据3.VIP 权限数据在新窗口打开

返回值

示例

```python
from xtquant import xtdata
#### 获取现货市场代码
spot_list = xtdata.get_stock_list_in_sector('现货市场指数')
print(spot_list)
#### 获取现货数据
spot_data = xtdata.get_market_data_ex(field_list=[], 
                                  stock_list=['S0010020001.spot'],
                                  period='1d',
                                  fill_data=False)
print(spot_data)

```

```python
#### 预计输出
['S0010010001.SPOT', 'S0010020001.SPOT', 'S0010030001.SPOT', 'S0010030002.SPOT', 'S0010040001.SPOT', 'S0010050001.SPOT', 'S0010050002.SPOT', 'S0010050003.SPOT', 'S0010050004.SPOT', 'S0010070001.SPOT', 'S0010080001.SPOT', 'S0010090001.SPOT', 'S0020010001.SPOT', 'S0020020001.SPOT', 'S0020030001.SPOT', 'S0020040001.SPOT', 'S0020050001.SPOT', 'S0020060001.SPOT', 'S0020070001.SPOT', 'S0020080001.SPOT', 'S0020090001.SPOT', 'S0020100001.SPOT', 'S0030010001.SPOT', 'S0030010002.SPOT', 'S0030020001.SPOT', 'S0030030001.SPOT', 'S0030040001.SPOT', 'S0030070001.SPOT', 'S0030080001.SPOT', 'S0030090001.SPOT', 'S0030090002.SPOT', 'S0030100001.SPOT', 'S0030110001.SPOT', 'S0030120001.SPOT', 'S0030120002.SPOT', 'S0030120003.SPOT', 'S0030120004.SPOT', 'S0030120005.SPOT', 'S0030140001.SPOT', 'S0030150001.SPOT', 'S0030150002.SPOT', 'S0030150003.SPOT', 'S0030150004.SPOT', 'S0030160001.SPOT', 'S0030170001.SPOT', 'S0030180001.SPOT', 'S0030180002.SPOT', 'S0030180003.SPOT', 'S0030190001.SPOT', 'S0030200001.SPOT', 'S0040010001.SPOT', 'S0040020001.SPOT', 'S0040030001.SPOT', 'S0040040001.SPOT', 'S0040050001.SPOT', 'S0040060001.SPOT', 'S0040070001.SPOT', 'S0040080001.SPOT', 'S0040090001.SPOT', 'S0040100001.SPOT', 'S0040110001.SPOT', 'S0040120001.SPOT', 'S0040130001.SPOT', 'S0040150001.SPOT', 'S0040160001.SPOT', 'S0040170001.SPOT']

{'S0010020001.SPOT':           amount   close    high     low    open  openInterest  preClose  \
19970701     0.0  2748.0  2748.0  2748.0  2748.0             0       0.0   
19970801     0.0  2720.0  2720.0  2720.0  2720.0             0       0.0   
19970901     0.0  2692.0  2692.0  2692.0  2692.0             0       0.0   
19971001     0.0  2720.0  2720.0  2720.0  2720.0             0       0.0   
19971101     0.0  2720.0  2720.0  2720.0  2720.0             0       0.0   
19971201     0.0  2720.0  2720.0  2720.0  2720.0             0       0.0   
          settelementPrice  suspendFlag           time  volume  
19970701            2748.0            0   867686400000       0  
19970801            2720.0            0   870364800000       0  
19970901            2692.0            0   873043200000       0  
19971001            2720.0            0   875635200000       0  
19971101            2720.0            0   878313600000       0  
19971201            2720.0            0   880905600000       0  
...

```

##### #期货列表

###### #金融期货列表

提供当前时间段内有效的金融期货合约数据（如行情数据等），

###### #支持的金融期货种类

#### #沪深 300 指数期货合约表

| 信息 | 内容 |
| --- | --- |
| 合约标的 | 沪深 300 指数 |
| 合约乘数 | 每点 300 元 |
| 报价单位 | 指数点 |
| 最小变动价位 | 0.2 点 |
| 合约月份 | 当月、下月及随后两个季月 |
| 交易时间 | 上午：9:30-11:30，下午：13:00-15:00 |
| 每日价格最大波动限制 | 上一个交易日结算价的±10% |
| 最低交易保证金 | 合约价值的 8% |
| 最后交易日 | 合约到期月份的第三个周五，遇国家法定假日顺延 |
| 交割日期 | 同最后交易日 |
| 交割方式 | 现金交割 |
| 交易代码 | IF |
| 上市交易所 | 中国金融期货交易所 |

#### #上证 50 股指期货合约表

| 信息 | 内容 |
| --- | --- |
| 合约标的 | 上证 50 指数 |
| 合约乘数 | 每点 300 元 |
| 报价单位 | 指数点 |
| 最小变动价位 | 0.2 点 |
| 合约月份 | 当月、下月及随后两个季月 |
| 交易时间 | 上午： 9:30-11:30，下午：13:00-15:00 |
| 每日价格最大波动限制 | 上一个交易日结算价的±10% |
| 最低交易保证金 | 合约价值的 8% |
| 最后交易日 | 合约到期月份的第三个周五，遇国家法定假日顺延 |
| 交割日期 | 同最后交易日 |
| 交割方式 | 现金交割 |
| 交易代码 | IH |
| 上市交易所 | 中国金融期货交易所 |

#### #中证 500 股指期货合约表

| 信息 | 内容 |
| --- | --- |
| 合约标的 | 中证 500 指数 |
| 合约乘数 | 每点 200 元 |
| 报价单位 | 指数点 |
| 最小变动价位 | 0.2 点 |
| 合约月份 | 当月、下月及随后两个季月 |
| 交易时间 | 上午： 9:30-11:30, 下午：13:00-15:00 |
| 每日价格最大波动限制 | 上一个交易日结算价的±10% |
| 最低交易保证金 | 合约价值的 8% |
| 最后交易日 | 合约到期月份的第三个周五，遇国家法定假日顺延 |
| 交割日期 | 同最后交易日 |
| 交割方式 | 现金交割 |
| 交易代码 | IC |
| 上市交易所 | 中国金融期货交易所 |

#### #中证 1000 股指期货合约表

| 信息 | 内容 |
| --- | --- |
| 合约标的 | 中证 1000 指数 |
| 合约乘数 | 每点 200 元 |
| 报价单位 | 指数点 |
| 最小变动价位 | 0.2 点 |
| 合约月份 | 当月、下月及随后两个季月 |
| 交易时间 | 上午： 9:30-11:30, 下午：13:00-15:00 |
| 每日价格最大波动限制 | 上一个交易日结算价的±10% |
| 最低交易保证金 | 合约价值的 8% |
| 最后交易日 | 合约到期月份的第三个周五，遇国家法定假日顺延 |
| 交割日期 | 同最后交易日 |
| 交割方式 | 现金交割 |
| 交易代码 | IM |
| 上市交易所 | 中国金融期货交易所 |

#### #2 年期国债期货合约表

| 信息 | 内容 |
| --- | --- |
| 合约标的 | 面值为 200 万元人民币、票面利率为 3%的名义中短期国债 |
| 可交割国债 | 发行期限不高于 5 年，合约到期月份首日剩余期限为 1.5-2.25 年的记账式附息国债 |
| 报价方式 | 百元净价报价 |
| 最小变动价位 | 0.005 元 |
| 合约月份 | 最近的三个季月（3 月、6 月、9 月、12 月中的最近三个月循环） |
| 交易时间 | 9:15 - 11:30, 13:00 - 15:15 |
| 最后交易日交易时间 | 9:15 - 11:30 |
| 每日价格最大波动限制 | 上一交易日结算价的±0.5% |
| 最低交易保证金 | 合约价值的 0.5% |
| 最后交易日 | 合约到期月份的第二个星期五 |
| 最后交割日 | 最后交易日后的第三个交易日 |
| 交割方式 | 实物交割 |
| 交易代码 | TS |
| 上市交易所 | 中国金融期货交易所 |

#### #5 年期国债期货合约表

| 信息 | 内容 |
| --- | --- |
| 合约标的 | 面值为 100 万元人民币、票面利率为 3%的名义中期国债 |
| 可交割国债 | 合约到期月份首日剩余期限为 4-5.25 年的记账式附息国债 |
| 报价方式 | 百元净价报价 |
| 最小变动价位 | 0.005 元 |
| 合约月份 | 最近的三个季月（3 月、6 月、9 月、12 月中的最近三个月循环） |
| 交易时间 | 09:15—11:30， 13:00—15:15 |
| 最后交易日交易时间 | 09:15—11:30 |
| 每日价格最大波动限制 | 上一交易日结算价的±1.2% |
| 最低交易保证金 | 合约价值的 1% |
| 最后交易日 | 合约到期月份的第二个星期五 |
| 最后交割日 | 最后交易日后的第三个交易日 |
| 交割方式 | 实物交割 |
| 交易代码 | TF |
| 上市交易所 | 中国金融期货交易所 |

#### #10 年期国债期货合约表

| 信息 | 内容 |
| --- | --- |
| 合约标的 | 面值为 100 万元人民币、票面利率为 3%的名义长期国债 |
| 可交割国债 | 合约到期月份首日剩余期限为 6.5-10.25 年的记账式附息国债 |
| 报价方式 | 百元净价报价 |
| 最小变动价位 | 0.005 元 |
| 合约月份 | 最近的三个季月（3 月、6 月、9 月、12 月中的最近三个月循环） |
| 交易时间 | 9:15 - 11:30，13:00 - 15:15 |
| 最后交易日交易时间 | 9:15 - 11:30 |
| 每日价格最大波动限制 | 上一交易日结算价的±2% |
| 最低交易保证金 | 合约价值的 2% |
| 最后交易日 | 合约到期月份的第二个星期五 |
| 最后交割日 | 最后交易日后的第三个交易日 |
| 交割方式 | 实物交割 |
| 交易代码 | T |
| 上市交易所 | 中国金融期货交易所 |

###### #商品期货列表

###### #主力连续合约及加权

主力合约生成规则

每个品种只有一个主连合约。主连合约于下一个交易日进行指向切换，切换前主连合约不变。当日成交量和持仓量都为最大的合约，确定为下一日主连合约，若当日成交量和持仓量都为最大的合约有多个，取其中的近月合约确定为下一日主连合约，若无当日成交量和持仓量同时最大的合约，取成交量最大的合约确定为下一日主连合约。

加权品种的价格规则

由当前品种全部可交易合约以实时持仓量为权重加权平均计算得到。 具体的计算方式是将该品种下所有交易合约价格和持仓量的乘积相加，得到的结果再除以这些合约持仓量的总和。

月份连续合约生成规则

月份连续合约是指将所有的相同月份合约连续拼接起来，生成的连续合约；

以AP01.ZF为例：ap01的合成规则是将AP401.ZF,AP301.ZF,AP201.ZF,AP101.ZF.....等苹果一月份合约拼接起来的连续合约

#### #中金所

| 名称 | 主力连续代码 | 加权合约代码 | 开始时间 | 退市时间 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 沪深 300 合约 | IF00.IF | IFJQ00.IF | 2010-04-16 |  |  |
| 5 年期国债合约 | TF00.IF | TFJQ00.IF | 2013-09-06 |  |  |
| 10 年期国债合约 | T00.IF | TJQ00.IF | 2015-03-20 |  |  |
| 中证 500 合约 | IC00.IF | ICJQ00.IF | 2015-04-16 |  |  |
| 上证 50 合约 | IH00.IF | IHJQ00.IF | 2015-04-16 |  |  |
| 2 年期国债合约 | TS00.IF | TSJQ00.IF | 2018-08-17 |  |  |
| 中证 1000 合约 | IM00.IF | IMJQ00.IF | 2022-07-22 |  |  |
| 30 年期国债合约 | TL00.IF | TLJQ00.IF | 2023-04-21 |  |  |

#### #大商所

| 名称 | 主力连续代码 | 加权合约代码 | 开始时间 | 退市时间 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 豆一合约 | a00.DF | aJQ00.DF | 2005-01-03 |  |  |
| 豆二合约 | b00.DF | bJQ00.DF | 2005-01-03 |  |  |
| 豆粕合约 | m00.DF | mJQ00.DF | 2005-01-03 |  |  |
| 玉米合约 | c00.DF | cJQ00.DF | 2005-01-03 |  |  |
| 豆油合约 | y00.DF | yJQ00.DF | 2006-01-09 |  |  |
| 聚乙烯合约 | l00.DF | lJQ00.DF | 2007-07-31 |  |  |
| 棕榈油合约 | p00.DF | pJQ00.DF | 2007-10-29 |  |  |
| 聚氯乙烯合约 | v00.DF | vJQ00.DF | 2009-05-25 |  |  |
| 焦炭合约 | j00.DF | jJQ00.DF | 2011-04-15 |  |  |
| 焦煤合约 | jm00.DF | jmJQ00.DF | 2013-03-22 |  |  |
| 铁矿石合约 | i00.DF | iJQ00.DF | 2013-10-18 |  |  |
| 鸡蛋合约 | jd00.DF | jdJQ00.DF | 2013-11-08 |  |  |
| 胶合板合约 | bb00.DF | bbJQ00.DF | 2013-12-06 |  |  |
| 纤维板合约 | fb00.DF | fbJQ00.DF | 2013-12-06 |  |  |
| 聚丙烯合约 | pp00.DF | ppJQ00.DF | 2014-02-28 |  |  |
| 玉米淀粉合约 | cs00.DF | csJQ00.DF | 2014-12-19 |  |  |
| 乙二醇合约 | eg00.DF | egJQ00.DF | 2018-12-10 |  |  |
| 粳米合约 | rr00.DF | rrJQ00.DF | 2019-08-16 |  |  |
| 苯乙烯合约 | eb00.DF | ebJQ00.DF | 2019-09-26 |  |  |
| 液化石油气合约 | pg00.DF | pgJQ00.DF | 2020-03-30 |  |  |
| 生猪合约 | lh00.DF | lhJQ00.DF | 2021-01-08 |  |  |

#### #上海国际能源交易中心

| 名称 | 主力连续代码 | 加权合约代码 | 开始时间 | 退市时间 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 原油合约 | sc00.INE | scJQ00.INE | 2018-03-27 |  |  |
| 20 号胶合约 | nr00.INE | nrJQ00.INE | 2019-08-12 |  |  |
| 低硫燃料油合约 | lu00.INE | luJQ00.INE | 2020-06-22 |  |  |
| 阴极铜合约 | bc00.INE | bcJQ00.INE | 2020-11-19 |  |  |
| 集运指数（欧线）合约 | ec00.INE | ecJQ00.INE | 2023-08-18 |  |  |

#### #广期所

| 名称 | 主力连续代码 | 加权合约代码 | 开始时间 | 退市时间 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 碳酸锂 | lc00.GF | lcJQ00.GF | 2023-07-21 |  |  |
| 工业硅 | si00.GF | siJQ00.GF | 2022-12-22 |  |  |

#### #上期所

| 名称 | 主力连续代码 | 加权合约代码 | 开始时间 | 退市时间 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 铝合约 | al00.SF | alJQ00.SF | 2005-01-03 |  |  |
| 天然橡胶合约 | ru00.SF | ruJQ00.SF | 2005-01-03 |  |  |
| 燃料油合约 | fu00.SF | fuJQ00.SF | 2005-01-03 |  |  |
| 铜合约 | cu00.SF | cuJQ00.SF | 2005-01-03 |  |  |
| 锌合约 | zn00.SF | znJQ00.SF | 2007-03-26 |  |  |
| 黄金合约 | au00.SF | auJQ00.SF | 2008-01-09 |  |  |
| 线材合约 | wr00.SF | wrJQ00.SF | 2009-03-27 |  |  |
| 螺纹钢合约 | rb00.SF | rbJQ00.SF | 2009-03-27 |  |  |
| 铅合约 | pb00.SF | pbJQ00.SF | 2011-03-24 |  |  |
| 白银合约 | ag00.SF | agJQ00.SF | 2012-05-10 |  |  |
| 石油沥青合约 | bu00.SF | buJQ00.SF | 2013-10-09 |  |  |
| 热轧卷板合约 | hc00.SF | hcJQ00.SF | 2014-03-21 |  |  |
| 锡合约 | sn00.SF | snJQ00.SF | 2015-03-27 |  |  |
| 镍合约 | ni00.SF | niJQ00.SF | 2015-03-27 |  |  |
| 纸浆合约 | sp00.SF | spJQ00.SF | 2018-11-27 |  |  |
| 不锈钢合约 | ss00.SF | ssJQ00.SF | 2019-09-25 |  |  |
| 氧化铝合约 | ao00.SF | aoJQ00.SF | 2023-06-19 |  |  |
| 丁二烯橡胶合约 | br00.SF | brJQ00.SF | 2023-07-28 |  |  |

#### #郑商所

| 名称 | 主力连续代码 | 加权合约代码 | 开始时间 | 退市时间 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 硬白小麦合约 | WT00.ZF | WTJQ00.ZF | 2005-01-03 | 2012-11-22 |  |
| 强麦合约 | WS00.ZF | WSJQ00.ZF | 2005-01-03 | 2013-05-23 | WS为旧的强麦合约代码，自WS 1305 停止执行 |
| 绿豆合约 | GN00.ZF | GNJQ00.ZF | 2005-01-03 | 2010-03-23 |  |
| 棉花合约 | CF00.ZF | CFJQ00.ZF | 2005-01-03 |  |  |
| 白糖合约 | SR00.ZF | SRJQ00.ZF | 2006-01-06 |  |  |
| PTA合约 | TA00.ZF | TAJQ00.ZF | 2006-12-18 |  |  |
| 菜籽油合约 | RO00.ZF | ROJQ00.ZF | 2007-06-08 | 2013-05-15 | RO为旧的菜籽油合约, 自RO 1305 停止执行 |
| 早籼稻合约 | ER00.ZF | ERJQ00.ZF | 2009-04-20 | 2013-05-23 | ER为旧的早籼稻合约, 自ER 1305 停止执行 |
| 甲醇合约 | MA00.ZF | MAJQ00.ZF | 2011-10-28 | 2015-05-15 |  |
| 普麦合约 | PM00.ZF | PMJQ00.ZF | 2012-01-17 |  |  |
| 菜籽油合约 | OI00.ZF | OIJQ00.ZF | 2012-07-16 |  | OI为新的菜籽油合约, 自OI 1307 开始执行 |
| 强麦合约 | WH00.ZF | WHJQ00.ZF | 2012-07-24 |  | WH为新的强麦合约代码，自WH 1307 开始执行 |
| 早籼稻合约 | RI00.ZF | RIJQ00.ZF | 2012-07-24 |  | RI为新的早籼稻合约, 自RI 1307 开始执行 |
| 玻璃合约 | FG00.ZF | FGJQ00.ZF | 2012-12-03 |  |  |
| 菜籽粕合约 | RM00.ZF | RMJQ00.ZF | 2012-12-28 |  |  |
| 油菜籽合约 | RS00.ZF | RSJQ00.ZF | 2012-12-28 |  |  |
| 动力煤合约 | TC00.ZF | TCJQ00.ZF | 2013-09-26 | 2016-04-08 | TC为旧的动力煤合约，自TC 1605 停止执行 |
| 粳稻谷合约 | JR00.ZF | JRJQ00.ZF | 2013-11-18 |  |  |
| 甲醇合约 | MA00.ZF | MAJQ00.ZF | 2014-06-17 |  | MA为新的甲醇合约代码，自MA 1506 开始执行 |
| 晚籼稻合约 | LR00.ZF | LRJQ00.ZF | 2014-07-08 |  |  |
| 硅铁合约 | SF00.ZF | SFJQ00.ZF | 2014-08-08 |  |  |
| 锰硅合约 | SM00.ZF | SMJQ00.ZF | 2014-08-08 |  |  |
| 动力煤合约 | ZC00.ZF | ZCJQ00.ZF | 2015-05-18 |  | ZC为新的动力煤合约，自ZC 1605 开始执行 |
| 棉纱合约 | CY00.ZF | CYJQ00.ZF | 2017-08-18 |  |  |
| 苹果合约 | AP00.ZF | APJQ00.ZF | 2017-12-22 |  |  |
| 红枣合约 | CJ00.ZF | CJJQ00.ZF | 2019-04-30 |  |  |
| 尿素合约 | UR00.ZF | URJQ00.ZF | 2019-08-09 |  |  |
| 纯碱合约 | SA00.ZF | SAJQ00.ZF | 2019-12-06 |  |  |
| 短纤合约 | PF00.ZF | PFJQ00.ZF | 2020-10-12 |  |  |
| 花生合约 | PK00.ZF | PKJQ00.ZF | 2021-02-01 |  |  |
| 烧碱合约 | SH00.ZF | SHJQ00.ZF | 2023-09-15 |  |  |
| 对二甲苯合约 | PX00.ZF | PXJQ00.ZF | 2023-09-15 |  |  |



---

### #获取股票概况

**来源**: [https://dict.thinktrader.net/dictionary/stock.html](https://dict.thinktrader.net/dictionary/stock.html)



##### #获取股票概况

包含股票的上市时间、退市时间、代码、名称、是否是ST等。

###### #获取合约基础信息数据

该信息每交易日9点更新

#### #内置Python

提示

旧版本客户端中，函数名为ContextInfo.get_instrumentdetail

调用方法

```python

ContextInfo.get_instrument_detail(stockcode)


```

释义

根据代码获取合约详细信息

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | 标的名称，必须是 'stock.market' 形式 |

返回值

根据stockcode返回一个dict。该字典数据key值有：

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| ExchangeID | string | 合约市场代码 |
| InstrumentID | string | 合约代码 |
| InstrumentName | string | 合约名称 |
| ProductID | string | 合约的品种ID(期货) |
| ProductName | string | 合约的品种名称(期货) |
| ProductType | int | 合约的类型, 默认-1,枚举值可参考下方说明 |
| ExchangeCode | string | 交易所代码 |
| UniCode | string | 统一规则代码 |
| CreateDate | str | 创建日期 |
| OpenDate | str | 上市日期（特殊值情况见表末） |
| ExpireDate | int | 退市日或者到期日（特殊值情况见表末） |
| PreClose | float | 前收盘价格 |
| SettlementPrice | float | 前结算价格 |
| UpStopPrice | float | 当日涨停价 |
| DownStopPrice | float | 当日跌停价 |
| FloatVolume | float | 流通股本（单位：股。注意，部分低等级客户端中此字段为FloatVolumn） |
| TotalVolume | float | 总股本（单位：股。注意，部分低等级客户端中此字段为FloatVolumn） |
| LongMarginRatio | float | 多头保证金率 |
| ShortMarginRatio | float | 空头保证金率 |
| PriceTick | float | 最小价格变动单位 |
| VolumeMultiple | int | 合约乘数(对期货以外的品种，默认是1) |
| MainContract | int | 主力合约标记，1、2、3分别表示第一主力合约，第二主力合约，第三主力合约 |
| LastVolume | int | 昨日持仓量 |
| InstrumentStatus | int | 合约停牌状态(<=0:正常交易（-1:复牌）;>=1停牌天数;) |
| IsTrading | bool | 合约是否可交易 |
| IsRecent | bool | 是否是近月合约 |

提示

字段OpenDate有以下几种特殊值： 19700101=新股, 19700102=老股东增发, 19700103=新债, 19700104=可转债, 19700105=配股， 19700106=配号 字段ExpireDate为0 或 99999999 时，表示该标的暂无退市日或到期日

字段ProductType对于股票以外的品种，有以下几种值

国内期货市场：1-期货 2-期权(DF SF ZF INE GF) 3-组合套利 4-即期 5-期转现 6-期权(IF) 7-结算价交易(tas) 沪深股票期权市场：0-认购 1-认沽 外盘： 1-100：期货， 101-200：现货, 201-300:股票相关 1：股指期货 2：能源期货 3：农业期货 4：金属期货 5：利率期货 6：汇率期货 7：数字货币期货 99：自定义合约期货 107：数字货币现货 201：股票 202：GDR 203：ETF 204：ETN 300：其他

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	data = C.get_instrumentdetail("000001.SZ")
	print(data)

```

```python
{'ExchangeID': 'SZ', 'InstrumentID': '000001', 'InstrumentName': '平安银行', 'ProductID': None, 'ProductName': None, 'CreateDate': 0, 'OpenDate': 19910403, 'ExpireDate': 99999999, 'PreClose': 10.69, 'SettlementPrice': 10.69, 'UpStopPrice': 11.76, 'DownStopPrice': 9.62, 'FloatVolumn': 19405546950.0, 'TotalVolumn': 19405918198.0, 'LongMarginRatio': None, 'ShortMarginRatio': None, 'PriceTick': 0.01, 'VolumeMultiple': 1, 'MainContract': None, 'LastVolume': None, 'InstrumentStatus': 0, 'IsTrading': None, 'IsRecent': None}


```

#### #原生Python

调用方法

```python
from xtquant import xtdata
xtdata.get_instrument_detail(stock_code)

```

参数

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| stock_code | string | 合约代码 |

返回值

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| ExchangeID | string | 合约市场代码 |
| InstrumentID | string | 合约代码 |
| InstrumentName | string | 合约名称 |
| ProductID | string | 合约的品种ID(期货) |
| ProductName | string | 合约的品种名称(期货) |
| ProductType | int | 合约的类型, 默认-1,枚举值可参考下方说明 |
| ExchangeCode | string | 交易所代码 |
| UniCode | string | 统一规则代码 |
| CreateDate | str | 创建日期 |
| OpenDate | str | 上市日期（特殊值情况见表末） |
| ExpireDate | int | 退市日或者到期日（特殊值情况见表末） |
| PreClose | float | 前收盘价格 |
| SettlementPrice | float | 前结算价格 |
| UpStopPrice | float | 当日涨停价 |
| DownStopPrice | float | 当日跌停价 |
| FloatVolume | float | 流通股本（单位：股。注意，部分低等级客户端中此字段为FloatVolumn） |
| TotalVolume | float | 总股本（单位：股。注意，部分低等级客户端中此字段为FloatVolumn） |
| LongMarginRatio | float | 多头保证金率 |
| ShortMarginRatio | float | 空头保证金率 |
| PriceTick | float | 最小价格变动单位 |
| VolumeMultiple | int | 合约乘数(对期货以外的品种，默认是1) |
| MainContract | int | 主力合约标记，1、2、3分别表示第一主力合约，第二主力合约，第三主力合约 |
| LastVolume | int | 昨日持仓量 |
| InstrumentStatus | int | 合约停牌状态(<=0:正常交易（-1:复牌）;>=1停牌天数;) |
| IsTrading | bool | 合约是否可交易 |
| IsRecent | bool | 是否是近月合约 |

提示

字段OpenDate有以下几种特殊值： 19700101=新股, 19700102=老股东增发, 19700103=新债, 19700104=可转债, 19700105=配股， 19700106=配号 字段ExpireDate为0 或 99999999 时，表示该标的暂无退市日或到期日

字段ProductType对于股票以外的品种，有以下几种值

国内期货市场：1-期货 2-期权(DF SF ZF INE GF) 3-组合套利 4-即期 5-期转现 6-期权(IF) 7-结算价交易(tas) 沪深股票期权市场：0-认购 1-认沽 外盘： 1-100：期货， 101-200：现货, 201-300:股票相关 1：股指期货 2：能源期货 3：农业期货 4：金属期货 5：利率期货 6：汇率期货 7：数字货币期货 99：自定义合约期货 107：数字货币现货 201：股票 202：GDR 203：ETF 204：ETN 300：其他

示例

```python
from xtquant import xtdata

#### 输出平安银行信息的中文名称
xtdata.get_instrument_detail("000001.SZ")

```

```python
{"ExchangeID": "SZ",
 "InstrumentID": "000001",
 "InstrumentName": "平安银行",
 "ProductID": "",
 "ProductName": "",
 "ExchangeCode": "000001",
 "UniCode": "000001",
 "CreateDate": "0",
 "OpenDate": "19910403",
 "ExpireDate": 99999999,
 "PreClose": 11.02,
 "SettlementPrice": 11.02,
 "UpStopPrice": 12.12,
 "DownStopPrice": 9.92,
 "FloatVolume": 19405546950.0,
 "TotalVolume": 19405918198.0,
 "LongMarginRatio": 1.7976931348623157e+308,
 "ShortMarginRatio": 1.7976931348623157e+308,
 "PriceTick": 0.01,
 "VolumeMultiple": 1,
 "MainContract": 2147483647,
 "LastVolume": 2147483647,
 "InstrumentStatus": 0,
 "IsTrading": False,
 "IsRecent": False,
 "ProductTradeQuota": 6488165,
 "ContractTradeQuota": 7209071,
 "ProductOpenInterestQuota": 7536740,
 "ContractOpenInterestQuota": 2097193}

```

###### #获取板块成分股列表

调用方法

```python
from xtquant import xtdata
xtdata.get_stock_list_in_sector(sector_name)

```

参数

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| sector_name | string | 版块名称 |

返回

示例

```python
from xtquant import xtdata
#### 获取沪深A股全部股票的代码
xtdata.get_stock_list_in_sector("沪深A股")

```

```python
['000001.SZ',
 '000002.SZ',
 '000004.SZ',
 '000005.SZ',
 '000006.SZ',
 '000007.SZ',
 '000008.SZ',
 '000009.SZ',
 '000010.SZ',
 '000011.SZ',
 '000012.SZ',
 '000014.SZ',
 '000016.SZ',
 '000017.SZ',
 '000019.SZ',
 '000020.SZ',
 '000021.SZ',
 '000023.SZ',
 '000025.SZ',
 '000026.SZ',
 '000027.SZ',
 '000028.SZ',
 '000029.SZ',
 '000030.SZ',
 '000031.SZ',
 ...]

```

###### #获取某只股票ST的历史

#### #内置python

提示

原型

```python
ContextInfo.get_his_st_data(stockcode)

```

释义

获取某只股票ST的历史

参数

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| stockcode | string | 股票代码，'stkcode.market'，如'000004.SZ' |

返回值

dict,st历史，key为ST,*ST,PT,历史未ST会返回{}

示例

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	print(C.get_his_st_data('000004.SZ'))

```

```python
{'ST': [['19990427', '20010306'], ['20070525', '20090421'], ['20100531', '20110608'], ['20220506', '20230628']], '*ST': [['20060421', '20070525'], ['20090421', '20100531']]}


```

#### #原生python

提示

调用方法

```python
from xtquant import xtdata
xtdata.get_his_st_data(stock_code)

```

参数

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| stock_code | string | 股票代码 |

返回值

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| ST | list | ST时间段 |
| *ST | list | *ST时间段 |
| PT | list | PT时间段 |

示例

```python
from xtquant import xtdata
import time
#### 下载市场历史ST情况
xtdata.download_his_st_data()

#### 由于download_his_st_data是异步函数，需要确保下载完成

time.sleep(3)

#### 获取000004.SZ历史ST情况
xtdata.get_his_st_data('000004.SZ')

```

```python
{"ST": [["19990427", "20010306"],
  ["20070525", "20090421"],
  ["20100531", "20110608"],
  ["20220506", "20230628"]],
 "*ST": [["20060421", "20070525"], ["20090421", "20100531"]]}

```

##### #获取行情数据

交易类数据提供股票的交易行情数据，通过API接口调用即可获取相应的数据。

具体请查看API, 数据获取部分行情相关接口数据获取函数在新窗口打开。

| 名称 | 描述 |
| --- | --- |
| get_market_data | 获取历史数据与实时行情(包含tick数据)，可查询多个标的多个数据字段，返回数据格式为 {field：DataFrame} |
| get_market_data_ex | 获取历史数据与实时行情(包含tick数据)，可查询多个标的多个数据字段，返回数据格式为 {stock_code：DataFrame} |
| get_local_data | 获取历史数据(包含tick数据)，可查询单个或多个标的多个数据字段，返回数据格式为 {stock_code：DataFrame} |
| get_full_tick | 获取最新的 tick 数据 |
| subscribe_whole_quote | 订阅多个标的实时tick数据 |

###### #获取历史行情与实时行情

提示

在gmd系列函数中，历史行情需要从本地读取，所以若想取历史行情，需要先将历史行情下载到本地，而实时行情是从服务器返回的

所以，若需要历史行情，请先使用界面端或者download_history函数进行下载；若需要最新行情，请向服务器进行订阅

特别的，对于xtdata.get_market_data_ex来说，由于没有subscribe参数，需要在参数外先进行订阅(subscribe_quote)才能获取最新行情

对于同时获取历史和实时行情的情况，gmd系列函数会自动进行拼接

#### #内置Python

调用方法

```python
ContextInfo.get_market_data_ex(
    fields=[], 
    stock_code=[], 
    period='follow', 
    start_time='', 
    end_time='', 
    count=-1, 
    dividend_type='follow', 
    fill_data=True, 
    subscribe=True)

```

释义

获取实时行情与历史行情数据

参数

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| field | list | 数据字段，详情见下方field字段表 |
| stock_list | list | 合约代码列表 |
| period | str | 数据周期，可选字段为:"tick""1m"的整数倍周期"5m"的整数倍周期"1d"的整数倍周期 |
| start_time | str | 数据起始时间，格式为 %Y%m%d 或 %Y%m%d%H%M%S，填""为获取历史最早一天 |
| end_time | str | 数据结束时间，格式为 %Y%m%d 或 %Y%m%d%H%M%S ，填""为截止到最新一天 |
| count | int | 数据个数 |
| dividend_type | str | 除权方式,可选值为'none'：不复权'front':前复权'back':后复权'front_ratio': 等比前复权'back_ratio': 等比后复权 |
| fill_data | bool | 是否填充数据 |
| subscribe | bool | 订阅数据开关，默认为True，设置为False时不做数据订阅，只读取本地已有数据。 |

| field | 数据类型 | 含义 |
| --- | --- | --- |
| time | int | 时间 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| close | float | 收盘价 |
| volume | float | 成交量 |
| amount | float | 成交额 |
| settle | float | 今结算 |
| openInterest | float | 持仓量 |
| preClose | float | 前收盘价 |
| suspendFlag | int | 停牌1停牌，0 不停牌 |

| 字段名 | 数据类型 | 含义 |
| --- | --- | --- |
| time | int | 时间戳 |
| stime | string | 时间戳字符串形式 |
| lastPrice | float | 最新价 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| lastClose | float | 前收盘价 |
| amount | float | 成交总额 |
| volume | int | 成交总量（手） |
| pvolume | int | 原始成交总量(未经过股手转换的成交总量)【不推荐使用】 |
| stockStatus | int | 证券状态 |
| openInterest | int | 若是股票，则openInt含义为股票状态，非股票则是持仓量openInt字段说明 |
| transactionNum | float | 成交笔数(期货没有，单独计算) |
| lastSettlementPrice | float | 前结算(股票为0) |
| settlementPrice | float | 今结算(股票为0) |
| askPrice | list[float] | 多档委卖价 |
| askVol | list[int] | 多档委卖量 |
| bidPrice | list[float] | 多档委买价 |
| bidVol | list[int] | 多档委买量 |

返回值

示例

```python
#### coding:gbk

def init(C):
  start_date = '20231001'# 格式"YYYYMMDD"，开始下载的日期，date = ""时全量下载
  end_date = "" 
  period = "1d" 

  need_download = 1  # 取数据是空值时，将need_download赋值为1，确保正确下载了历史数据
  
  code_list = ["000001.SZ", "600519.SH"] # 股票列表

  if need_download: # 判断要不要下载数据, gmd系列函数都是从本地读取历史数据,从服务器订阅获取最新数据
    my_download(code_list, period, start_date, end_date)
  
  ############ 仅获取历史行情 #####################
  subscribe = False # 设置订阅参数，使gmd_ex仅返回本地数据
  count = -1 # 设置count参数，使gmd_ex返回全部数据
  data1 = C.get_market_data_ex([],code_list,period = period, start_time = start_date, end_time = end_date,subscribe = subscribe)

  ############ 仅获取最新行情 #####################
  subscribe = True # 设置订阅参数，使gmd_ex仅返回最新行情
  count = 1 # 设置count参数，使gmd_ex仅返回最新行情数据
  data2 = C.get_market_data_ex([],code_list,period = period, start_time = start_date, end_time = end_date,subscribe = subscribe, count = 1) # count 设置为1，使返回值只包含最新行情

  ############ 获取历史行情+最新行情 #####################
  subscribe = True # 设置订阅参数，使gmd_ex仅返回最新行情
  count = -1 # 设置count参数，使gmd_ex返回全部数据
  data3 = C.get_market_data_ex([],code_list,period = period, start_time = start_date, end_time = end_date,subscribe = subscribe, count = -1) # count 设置为-1，使返回值包含最新行情和历史行情


  print(data1[code_list[0]].tail())# 行情数据查看
  print(data2[code_list[0]].tail())
  print(data3[code_list[0]].tail())

def handlebar(C):
  return


def my_download(stock_list,period,start_date = '', end_date = ''):
  '''
  用于显示下载进度
  '''
  if "d" in period:
    period = "1d"
  elif "m" in period:
    if int(period[0]) < 5:
      period = "1m"
    else:
      period = "5m"
  elif "tick" == period:
    pass
  else:
    raise KeyboardInterrupt("周期传入错误")


  n = 1
  num = len(stock_list)
  for i in stock_list:
    print(f"当前正在下载{n}/{num}")
    
    download_history_data(i,period,start_date, end_date)
    n += 1
  print("下载任务结束")


```

```python
当前正在下载1/2
当前正在下载2/2
下载任务结束
start simulation mode
                amount  close   high    low   open  openInterest  preClose  \
stime                                                                        
20231124  6.914234e+08  10.10  10.13  10.08  10.11            15     10.15   
20231127  8.362684e+08  10.01  10.09   9.97  10.09            15     10.10   
20231128  7.844058e+08   9.95  10.02   9.95   9.99            15     10.01   
20231129  1.438320e+09   9.72   9.97   9.70   9.95            15      9.95   
20231130  8.714817e+08   9.68   9.73   9.62   9.69            15      9.72   

          settelementPrice     stime  suspendFlag           time   volume  
stime                                                                      
20231124               0.0  20231124            0  1700755200000   684695  
20231127               0.0  20231127            0  1701014400000   836188  
20231128               0.0  20231128            0  1701100800000   786175  
20231129               0.0  20231129            0  1701187200000  1467597  
20231130               0.0  20231130            0  1701273600000   901765  

```

```python
start simulation mode
                amount  close  high   low  open  openInterest  preClose  \
stime                                                                     
20231130  8.714817e+08   9.68  9.73  9.62  9.69            15      9.72   

          settelementPrice     stime  suspendFlag           time  volume  
stime                                                                     
20231130               0.0  20231130            0  1701273600000  901765  


```

```python

start simulation mode
                amount  close   high    low   open  openInterest  preClose  \
stime                                                                        
20231124  6.914234e+08  10.10  10.13  10.08  10.11            15     10.15   
20231127  8.362684e+08  10.01  10.09   9.97  10.09            15     10.10   
20231128  7.844058e+08   9.95  10.02   9.95   9.99            15     10.01   
20231129  1.438320e+09   9.72   9.97   9.70   9.95            15      9.95   
20231130  8.714817e+08   9.68   9.73   9.62   9.69            15      9.72   

          settelementPrice     stime  suspendFlag           time   volume  
stime                                                                      
20231124               0.0  20231124            0  1700755200000   684695  
20231127               0.0  20231127            0  1701014400000   836188  
20231128               0.0  20231128            0  1701100800000   786175  
20231129               0.0  20231129            0  1701187200000  1467597  
20231130               0.0  20231130            0  1701273600000   901765  


```

#### #原生Python

调用方法

```python
from xtquant import xtdata
xtdata.get_market_data_ex(
    field_list=[],# 字段
    stock_list=[],# 合约代码列表
    period='1d',# 数据周期——1m、5m、1d、tick
    start_time='',# 数据起始时间%Y%m%d或%Y%m%d%H%M%S
    end_time='',# 数据结束时间%Y%m%d或%Y%m%d%H%M%S
    count=-1, # 数据个数
    dividend_type='none', # 除权方式
    fill_data=True, # 是否填充数据
)

```

参数

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| field | list | 数据字段，详情见下方field字段表 |
| stock_list | list | 合约代码列表 |
| period | str | 数据周期——1m、5m、1d、tick |
| start_time | str | 数据起始时间，格式为 %Y%m%d 或 %Y%m%d%H%M%S，填""为获取历史最早一天 |
| end_time | str | 数据结束时间，格式为 %Y%m%d 或 %Y%m%d%H%M%S ，填""为截止到最新一天 |
| count | int | 数据个数 |
| dividend_type | str | 除权方式 |
| fill_data | bool | 是否填充数据 |

| field | 数据类型 | 含义 |
| --- | --- | --- |
| time | int | 时间 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| close | float | 收盘价 |
| volume | float | 成交量 |
| amount | float | 成交额 |
| settle | float | 今结算 |
| openInterest | float | 持仓量 |
| preClose | float | 前收盘价 |
| suspendFlag | int | 停牌1停牌，0 不停牌 |

| 字段名 | 数据类型 | 含义 |
| --- | --- | --- |
| time | int | 时间戳 |
| stime | string | 时间戳字符串形式 |
| lastPrice | float | 最新价 |
| open | float | 开盘价 |
| high | float | 最高价 |
| low | float | 最低价 |
| lastClose | float | 前收盘价 |
| amount | float | 成交总额 |
| volume | int | 成交总量（手） |
| pvolume | int | 原始成交总量(未经过股手转换的成交总量)【不推荐使用】 |
| stockStatus | int | 证券状态 |
| openInterest | int | 若是股票，则openInt含义为股票状态，非股票则是持仓量openInt字段说明 |
| transactionNum | float | 成交笔数(期货没有，单独计算) |
| lastSettlementPrice | float | 前结算(股票为0) |
| settlementPrice | float | 今结算(股票为0) |
| askPrice | list[float] | 多档委卖价 |
| askVol | list[int] | 多档委卖量 |
| bidPrice | list[float] | 多档委买价 |
| bidVol | list[int] | 多档委买量 |

返回值

示例

```python

from xtquant import xtdata
import time


def my_download(stock_list:list,period:str,start_date = '', end_date = ''):
    '''
    用于显示下载进度
    '''
    import string
    
    if [i for i in ["d","w","mon","q","y",] if i in period]:
        period = "1d"
    elif "m" in period:
        numb = period.translate(str.maketrans("", "", string.ascii_letters))
        if int(numb) < 5:
            period = "1m"
        else:
            period = "5m"
    elif "tick" == period:
        pass
    else:
        raise KeyboardInterrupt("周期传入错误")


    n = 1
    num = len(stock_list)
    for i in stock_list:
        print(f"当前正在下载 {period} {n}/{num}")
        
        xtdata.download_history_data(i,period,start_date, end_date)
        n += 1
    print("下载任务结束")

def do_subscribe_quote(stock_list:list, period:str):
  for i in stock_list:
    xtdata.subscribe_quote(i,period = period)
  time.sleep(1) # 等待订阅完成

if __name__ == "__main__":

  start_date = '20231001'# 格式"YYYYMMDD"，开始下载的日期，date = ""时全量下载
  end_date = "" 
  period = "1d" 

  need_download = 1  # 取数据是空值时，将need_download赋值为1，确保正确下载了历史数据
  
  code_list = ["000001.SZ", "600519.SH"] # 股票列表

  if need_download: # 判断要不要下载数据, gmd系列函数都是从本地读取历史数据,从服务器订阅获取最新数据
    my_download(code_list, period, start_date, end_date)
  
  ############ 仅获取历史行情 #####################
  count = -1 # 设置count参数，使gmd_ex返回全部数据
  data1 = xtdata.get_market_data_ex([],code_list,period = period, start_time = start_date, end_time = end_date)

  ############ 仅获取最新行情 #####################
  do_subscribe_quote(code_list,period)# 设置订阅参数，使gmd_ex取到最新行情
  count = 1 # 设置count参数，使gmd_ex仅返回最新行情数据
  data2 = xtdata.get_market_data_ex([],code_list,period = period, start_time = start_date, end_time = end_date, count = 1) # count 设置为1，使返回值只包含最新行情

  ############ 获取历史行情+最新行情 #####################
  do_subscribe_quote(code_list,period) # 设置订阅参数，使gmd_ex取到最新行情
  count = -1 # 设置count参数，使gmd_ex返回全部数据
  data3 = xtdata.get_market_data_ex([],code_list,period = period, start_time = start_date, end_time = end_date, count = -1) # count 设置为1，使返回值只包含最新行情


  print(data1[code_list[0]].tail())# 行情数据查看
  print(data2[code_list[0]].tail())
  print(data3[code_list[0]].tail())




```

```python
当前正在下载1/2
当前正在下载2/2
下载任务结束

                amount  close   high    low   open  openInterest  preClose  \
stime                                                                        
20231124  6.914234e+08  10.10  10.13  10.08  10.11            15     10.15   
20231127  8.362684e+08  10.01  10.09   9.97  10.09            15     10.10   
20231128  7.844058e+08   9.95  10.02   9.95   9.99            15     10.01   
20231129  1.438320e+09   9.72   9.97   9.70   9.95            15      9.95   
20231130  8.714817e+08   9.68   9.73   9.62   9.69            15      9.72   

          settelementPrice     stime  suspendFlag           time   volume  
stime                                                                      
20231124               0.0  20231124            0  1700755200000   684695  
20231127               0.0  20231127            0  1701014400000   836188  
20231128               0.0  20231128            0  1701100800000   786175  
20231129               0.0  20231129            0  1701187200000  1467597  
20231130               0.0  20231130            0  1701273600000   901765  

```

```python

                amount  close  high   low  open  openInterest  preClose  \
stime                                                                     
20231130  8.714817e+08   9.68  9.73  9.62  9.69            15      9.72   

          settelementPrice     stime  suspendFlag           time  volume  
stime                                                                     
20231130               0.0  20231130            0  1701273600000  901765  


```

```python

                amount  close   high    low   open  openInterest  preClose  \
stime                                                                        
20231124  6.914234e+08  10.10  10.13  10.08  10.11            15     10.15   
20231127  8.362684e+08  10.01  10.09   9.97  10.09            15     10.10   
20231128  7.844058e+08   9.95  10.02   9.95   9.99            15     10.01   
20231129  1.438320e+09   9.72   9.97   9.70   9.95            15      9.95   
20231130  8.714817e+08   9.68   9.73   9.62   9.69            15      9.72   

          settelementPrice     stime  suspendFlag           time   volume  
stime                                                                      
20231124               0.0  20231124            0  1700755200000   684695  
20231127               0.0  20231127            0  1701014400000   836188  
20231128               0.0  20231128            0  1701100800000   786175  
20231129               0.0  20231129            0  1701187200000  1467597  
20231130               0.0  20231130            0  1701273600000   901765  


```

###### #【🔔迅投研专属】获取股票历史涨跌停价格

#### #原生Python

提示

获取该数据前需要先调用xtdata.download_history_data进行下载，period参数选择"stoppricedata"

该数据通过get_market_data_ex接口获取，period参数选择"stoppricedata"

若是只需要最新一天的涨跌停价格，可通过get_instrument_detail的UpStopPrice和DownStopPrice字段获取

该数据是VIP权限数据在新窗口打开

调用方法

```python
get_market_data_ex([],stock_list,period="stoppricedata",start_time = "", end_time = "")

```

参数

| 参数名称 | 类型 | 描述 |
| --- | --- | --- |
| field_list | list | 数据字段列表，传空则为全部字段 |
| stock_list | list | 合约代码列表 |
| period | string | 周期 |
| start_time | string | 起始时间 |
| end_time | string | 结束时间 |
| count | int | 数据个数。默认参数，大于等于0时，若指定了start_time，end_time，此时以end_time为基准向前取count条；若start_time，end_time缺省，默认取本地数据最新的count条数据；若start_time，end_time，count都缺省时，默认取本地全部数据 |

返回值

返回一个 {stock_code:pd.DataFrame} 结构的dict对象，默认的列索引为取得的全部字段. 如果给定了fields参数, 则列索引与给定的fields对应.

示例

```python

from xtquant import xtdata

stock_list = xtdata.get_stock_list_in_sector("沪深A股")[:5]

#### 下载涨跌停价格数据
for i in stock_list:
  xtdata.download_history_data(i, 'stoppricedata', '', '')

#### 获取涨跌停价格数据
data = xtdata.get_market_data_ex([], stock_list, 'stoppricedata', '', '')

print(data)


```

```python

{'000001.SZ':                time    涨停价   跌停价
 0      663004800000   0.00  0.00
 1      663609600000   0.00  0.00
 2      664214400000   0.00  0.00
 3      664819200000   0.00  0.00
 4      665424000000   0.00  0.00
 ...             ...    ...   ...
 7824  1701360000000  10.65  8.71
 7825  1701619200000  10.63  8.69
 7826  1701705600000  10.59  8.67
 7827  1701792000000  10.43  8.53
 7828  1701878400000  10.45  8.55
 
 [7829 rows x 3 columns],
 '000002.SZ':                time    涨停价    跌停价
 0      663004800000   0.00   0.00
 1      664214400000   0.00   0.00
 2      665078400000   0.00   0.00
 3      665164800000   0.00   0.00
 4      665424000000   0.00   0.00
 ...             ...    ...    ...
 7816  1701360000000  12.58  10.30
 7817  1701619200000  12.54  10.26
 7818  1701705600000  12.30  10.06
 7819  1701792000000  11.87   9.71
 7820  1701878400000  11.94   9.77
 
 [7821 rows x 3 columns],
 '000004.SZ':                time    涨停价    跌停价
 0      663004800000   0.00   0.00
 1      663609600000   0.00   0.00
 2      663782400000   0.00   0.00
 3      663868800000   0.00   0.00
 4      663955200000   0.00   0.00
 ...             ...    ...    ...
 7687  1701360000000  19.09  15.62
 7688  1701619200000  19.71  16.13
 7689  1701705600000  19.94  16.32
 7690  1701792000000  19.00  15.54
 7691  1701878400000  18.72  15.32
 
 [7692 rows x 3 columns],
 '000005.SZ':                time   涨停价   跌停价
 0      661536000000  0.00  0.00
 1      661622400000  0.00  0.00
 2      661708800000  0.00  0.00
 3      661968000000  0.00  0.00
 4      662054400000  0.00  0.00
 ...             ...   ...   ...
 7303  1701360000000  1.47  1.33
 7304  1701619200000  1.47  1.33
 7305  1701705600000  1.48  1.34
 7306  1701792000000  1.48  1.34
 7307  1701878400000  1.47  1.33
 
 [7308 rows x 3 columns],
 '000006.SZ':                time   涨停价   跌停价
 0      704304000000  0.00  0.00
 1      704390400000  0.00  0.00
 2      704476800000  0.00  0.00
 3      704563200000  0.00  0.00
 4      704822400000  0.00  0.00
 ...             ...   ...   ...
 7491  1701360000000  5.09  4.17
 7492  1701619200000  5.14  4.20
 7493  1701705600000  5.12  4.19
 7494  1701792000000  5.07  4.15
 7495  1701878400000  5.27  4.31
 
 [7496 rows x 3 columns]}


```

###### #【🔔迅投研专属】股票快照指标

提供标的的量比，涨速，换手率等数据

提示

#### #原生python

调用方法

```python
xtdata.get_market_data_ex([],stock_list,period="snapshotindex",start_time = "", end_time = "")

```

返回值

分两种，当使用gmd_ex函数获取时:

当使用callback函数时：

示例

```python
from xtquant import xtdata

def f(data):
    print(data)

#### 获取前需要先订阅，该数据通过指定period = 'snapshotindex'获取
xtdata.subscribe_quote("000001.SZ",period = 'snapshotindex', count = -1,callback = f)

data = xtdata.get_market_data_ex([],["000001.SZ"],period="snapshotindex",start_time = "", end_time = "",count = 10)
print(data)

```

```python
{'000001.SZ':                          time     量比  1分钟涨速  5分钟涨速      3日涨幅      5日涨幅  \
 20230724093000  1690162200000   0.00   0.00   0.00  0.001768  0.001768   
 20230724093100  1690162260000  10.53  -0.09  -0.09  0.000000  0.000000   
 20230724093200  1690162320000   6.84  -0.35  -0.44 -0.003537 -0.003537   
 20230724093300  1690162380000   6.42   0.09  -0.35 -0.002653 -0.002653   
 20230724093400  1690162440000   6.04  -0.09  -0.44 -0.003537 -0.003537   
 ...                       ...    ...    ...    ...       ...       ...   
 20240229143000  1709188200000   0.51   0.00   0.10 -0.003799 -0.037615   
 20240229143100  1709188260000   0.51   0.00   0.00 -0.003799 -0.037615   
 20240229143200  1709188320000   0.51   0.00   0.00 -0.003799 -0.037615   
 20240229143300  1709188380000   0.51   0.00   0.10 -0.003799 -0.037615   
 20240229143400  1709188440000   0.51   0.10   0.19 -0.002849 -0.036697   
 
                    10日涨幅      3日换手      5日换手     10日换手  
 20230724093000  0.011607  0.004827  0.009229  0.028597  
 20230724093100  0.009821  0.004901  0.009303  0.028672  
 20230724093200  0.006250  0.004936  0.009337  0.028706  
 20230724093300  0.007143  0.004993  0.009395  0.028763  
 20230724093400  0.006250  0.005044  0.009445  0.028814  
 ...                  ...       ...       ...       ...  
 20240229143000  0.091571  0.033694  0.066829  0.140845  
 20240229143100  0.091571  0.033734  0.066870  0.140886  
 20240229143200  0.091571  0.033758  0.066894  0.140910  
 20240229143300  0.091571  0.033826  0.066961  0.140977  
 20240229143400  0.092612  0.033828  0.066963  0.140979  
 
 [35134 rows x 10 columns]}

{'000001.SZ': [{'time': 1709188440000, '量比': 0.51, '1分钟涨速': 0.0, '5分钟涨速': 0.1, '3日涨幅': -0.0037, '5日涨幅': -0.0376, '10日涨幅': 0.0915, '3日换手': 0.0338, '5日换手': 0.0669, '10日换手': 0.1409}]}
{'000001.SZ': [{'time': 1709188440000, '量比': 0.51, '1分钟涨速': 0.19, '5分钟涨速': 0.1, '3日涨幅': -0.0028, '5日涨幅': -0.0366, '10日涨幅': 0.0926, '3日换手': 0.0338, '5日换手': 0.0669, '10日换手': 0.1409}]}


```

###### #涨跌停/集合竞价表现

#### #原生python

提供开盘集合竞价成交量，收盘集合竞价成交量，炸板次数，涨停金额等数据

提示

调用方法

```python
xtdata.get_market_data_ex([],stock_list,period="limitupperformance",start_time = "", end_time = "")

```

返回值

| 字段名 | 数据类型 | 含义 |
| --- | --- | --- |
| time | int | 时间戳 |
| openVol | int | 开盘集合竞价的成交量 |
| closeVol | int | 收盘集合竞价的成交量 |
| finalVol | int | 盘后定价的成交量 |
| startUp | int | 涨停开始时间 |
| endUp | int | 涨停结束时间 |
| breakUp | int | 炸板次数 |
| upAmount | float | 涨停金额 |
| startDn | int | 跌停开始时间 |
| endDn | int | 跌停结束时间 |
| breakDn | int | 开板次数 |
| dnAmount | float | 跌停金额 |
| direct | int | 涨跌方向 0-无 1-涨停 2-跌停 |
| sealVolRatio | float | 封成比 |
| sealFreeRatio | float | 封流比 |
| bidPreRatio | float | 竞昨比 |
| sealCount | int | 几板 |
| sealDays | int | 几天 |
| sealBreak | int | 封板中断天数 |

示例

```python
from xtquant import xtdata


def f(data):
    print(data)

period = "limitupperformance"
stock = "000001.SZ"
ls = [stock]
xtdata.download_history_data2(ls,period = period) # 下载历史数据

#### 获取前需要先订阅，该数据通过指定period = 'limitupperformance'获取
xtdata.subscribe_quote(stock,period = 'limitupperformance', count = -1,callback = f)

data = xtdata.get_market_data_ex([],[stock],period="limitupperformance",start_time = "", end_time = "",count = 10)
print(data)

```

```python
{'000001.SZ':                          time  openVol  closeVol  finalVol  startUp  endUp  \
 20190531000000  1559232000000     6334     15124         0        0      0   
 20190603000000  1559491200000     6873     10702         0        0      0   
 20190604000000  1559577600000     4707      5957         0        0      0   
 20190605000000  1559664000000     9472      3344         0        0      0   
 20190606000000  1559750400000     4165      6051         0        0      0   
 ...                       ...      ...       ...       ...      ...    ...   
 20240513000000  1715529600000    19142     13848         0        0      0   
 20240514000000  1715616000000    15960     15193         0        0      0   
 20240515000000  1715702400000     4481     11689         0        0      0   
 20240516000000  1715788800000     3377     25695         0        0      0   
 20240517000000  1715875200000    31414     51721         0        0      0   
 
                 breakUp  upAmount  startDn  endDn  breakDn  dnAmount  direct  \
 20190531000000        0       0.0        0      0        0       0.0       0   
 20190603000000        0       0.0        0      0        0       0.0       0   
 20190604000000        0       0.0        0      0        0       0.0       0   
 20190605000000        0       0.0        0      0        0       0.0       0   
 20190606000000        0       0.0        0      0        0       0.0       0   
 ...                 ...       ...      ...    ...      ...       ...     ...   
 20240513000000        0       0.0        0      0        0       0.0       0   
 20240514000000        0       0.0        0      0        0       0.0       0   
 20240515000000        0       0.0        0      0        0       0.0       0   
 20240516000000        0       0.0        0      0        0       0.0       0   
 20240517000000        0       0.0        0      0        0       0.0       0   
 
                 sealVolRatio  sealFreeRatio  bidPreRatio  sealCount  sealDays  \
 20190531000000           0.0            0.0     0.980064          0         0   
 20190603000000           0.0            0.0     1.000737          0         0   
 20190604000000           0.0            0.0     0.311162          0         0   
 20190605000000           0.0            0.0     0.971831          0         0   
 20190606000000           0.0            0.0     0.556155          0         0   
 ...                      ...            ...          ...        ...       ...   
 20240513000000           0.0            0.0     1.082793          0         0   
 20240514000000           0.0            0.0     1.137969          0         0   
 20240515000000           0.0            0.0     0.416533          0         0   
 20240516000000           0.0            0.0     0.388922          0         0   
 20240517000000           0.0            0.0     1.021164          0         0   
 
                 sealBreak  
 20190531000000          0  
 20190603000000          0  
 20190604000000          0  
 20190605000000          0  
 20190606000000          0  
 ...                   ...  
 20240513000000          0  
 20240514000000          0  
 20240515000000          0  
 20240516000000          0  
 20240517000000          0  
 
 [1204 rows x 19 columns]}


```

##### #获取股票资金流向数据

获取一只或者多只股票在一个时间段内的资金流向数据

提示

1.该数据通过get_market_data和get_market_data_ex接口获取，period参数选择transactioncount1d或者transactioncount1m2.获取历史数据前需要先用download_history_data下载历史数据3.VIP 权限数据在新窗口打开

###### #内置python

原型

```python
#### 逐笔成交统计日级
C.get_market_data_ex([],stock_list,period="transactioncount1d",start_time = "", end_time = "")
#### 逐步成交统计1分钟级
C.get_market_data_ex([],stock_list,period="transactioncount1m",start_time = "", end_time = "")

```

参数

除period参数需指定为transactioncount1d或者transactioncount1m外，其余参数与ContextInfo.get_market_data_ex在新窗口打开一致

返回值

提示

特大单：成交金额大于或等于100万元或成交量大于或等于5000手

大单：成交金额大于或等于20万元或成交量大于或等于1000手

中单：成交金额大于或等于4万元或成交量大于或等于200手

小单：其它为小单

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| time | int | 时间戳 |
| bidNumber | int | 主买单总单数 |
| offNumber | int | 主卖单总单数 |
| ddx | float | 大单动向 |
| ddy | float | 涨跌动因 |
| ddz | float | 大单差分 |
| netOrder | int | 净挂单量 |
| netWithdraw | int | 净撤单量 |
| withdrawBid | int | 总撤买量 |
| withdrawOff | int | 总撤卖量 |
| bidNumberDx | int | 主买单总单数增量 |
| offNumberDx | int | 主卖单总单数增量 |
| transactionNumber | int | 成交笔数增量 |
| bidMostAmount | float | 主买特大单成交额 |
| bidBigAmount | float | 主买大单成交额 |
| bidMediumAmount | float | 主买中单成交额 |
| bidSmallAmount | float | 主买小单成交额 |
| bidTotalAmount | float | 主买累计成交额 |
| offMostAmount | float | 主卖特大单成交额 |
| offBigAmount | float | 主卖大单成交额 |
| offMediumAmount | float | 主卖中单成交额 |
| offSmallAmount | float | 主卖小单成交额 |
| offTotalAmount | float | 主卖累计成交额 |
| unactiveBidMostAmount | float | 被动买特大单成交额 |
| unactiveBidBigAmount | float | 被动买大单成交额 |
| unactiveBidMediumAmount | float | 被动买中单成交额 |
| unactiveBidSmallAmount | float | 被动买小单成交额 |
| unactiveBidTotalAmount | float | 被动买累计成交额 |
| unactiveOffMostAmount | float | 被动卖特大单成交额 |
| unactiveOffBigAmount | float | 被动卖大单成交额 |
| unactiveOffMediumAmount | float | 被动卖中单成交额 |
| unactiveOffSmallAmount | float | 被动卖小单成交额 |
| unactiveOffTotalAmount | float | 被动卖累计成交额 |
| netInflowMostAmount | float | 净流入超大单成交额 |
| netInflowBigAmount | float | 净流入大单成交额 |
| netInflowMediumAmount | float | 净流入中单成交额 |
| netInflowSmallAmount | float | 净流入小单成交额 |
| bidMostVolume | int | 主买特大单成交量 |
| bidBigVolume | int | 主买大单成交量 |
| bidMediumVolume | int | 主买中单成交量 |
| bidSmallVolume | int | 主买小单成交量 |
| bidTotalVolume | int | 主买累计成交量 |
| offMostVolume | int | 主卖特大单成交量 |
| offBigVolume | int | 主卖大单成交量 |
| offMediumVolume | int | 主卖中单成交量 |
| offSmallVolume | int | 主卖小单成交量 |
| offTotalVolume | int | 主卖累计成交量 |
| unactiveBidMostVolume | int | 被动买特大单成交量 |
| unactiveBidBigVolume | int | 被动买大单成交量 |
| unactiveBidMediumVolume | int | 被动买中单成交量 |
| unactiveBidSmallVolume | int | 被动买小单成交量 |
| unactiveBidTotalVolume | int | 被动买累计成交量 |
| unactiveOffMostVolume | int | 被动卖特大单成交量 |
| unactiveOffBigVolume | int | 被动卖大单成交量 |
| unactiveOffMediumVolume | int | 被动卖中单成交量 |
| unactiveOffSmallVolume | int | 被动卖小单成交量 |
| unactiveOffTotalVolume | int | 被动卖累计成交量 |
| netInflowMostVolume | int | 净流入超大单成交量 |
| netInflowBigVolume | int | 净流入大单成交量 |
| netInflowMediumVolume | int | 净流入中单成交量 |
| netInflowSmallVolume | int | 净流入小单成交量 |
| bidMostAmountDx | float | 主买特大单成交额增量 |
| bidBigAmountDx | float | 主买大单成交额增量 |
| bidMediumAmountDx | float | 主买中单成交额增量 |
| bidSmallAmountDx | float | 主买小单成交额增量 |
| bidTotalAmountDx | float | 主买累计成交额增量 |
| offMostAmountDx | float | 主卖特大单成交额增量 |
| offBigAmountDx | float | 主卖大单成交额增量 |
| offMediumAmountDx | float | 主卖中单成交额增量 |
| offSmallAmountDx | float | 主卖小单成交额增量 |
| offTotalAmountDx | float | 主卖累计成交额增量 |
| unactiveBidMostAmountDx | float | 被动买特大单成交额增量 |
| unactiveBidBigAmountDx | float | 被动买大单成交额增量 |
| unactiveBidMediumAmountDx | float | 被动买中单成交额增量 |
| unactiveBidSmallAmountDx | float | 被动买小单成交额增量 |
| unactiveBidTotalAmountDx | float | 被动买累计成交额增量 |
| unactiveOffMostAmountDx | float | 被动卖特大单成交额增量 |
| unactiveOffBigAmountDx | float | 被动卖大单成交额增量 |
| unactiveOffMediumAmountDx | float | 被动卖中单成交额增量 |
| unactiveOffSmallAmountDx | float | 被动卖小单成交额增量 |
| unactiveOffTotalAmountDx | float | 被动卖累计成交额增量 |
| netInflowMostAmountDx | float | 净流入超大单成交额增量 |
| netInflowBigAmountDx | float | 净流入大单成交额增量 |
| netInflowMediumAmountDx | float | 净流入中单成交额增量 |
| netInflowSmallAmountDx | float | 净流入小单成交额增量 |
| bidMostVolumeDx | int | 主买特大单成交量增量 |
| bidBigVolumeDx | int | 主买大单成交量增量 |
| bidMediumVolumeDx | int | 主买中单成交量增量 |
| bidSmallVolumeDx | int | 主买小单成交量增量 |
| bidTotalVolumeDx | int | 主买累计成交量增量 |
| offMostVolumeDx | int | 主卖特大单成交量增量 |
| offBigVolumeDx | int | 主卖大单成交量增量 |
| offMediumVolumeDx | int | 主卖中单成交量增量 |
| offSmallVolumeDx | int | 主卖小单成交量增量 |
| offTotalVolumeDx | int | 主卖累计成交量增量 |
| unactiveBidMostVolumeDx | int | 被动买特大单成交量增量 |
| unactiveBidBigVolumeDx | int | 被动买大单成交量增量 |
| unactiveBidMediumVolumeDx | int | 被动买中单成交量增量 |
| unactiveBidSmallVolumeDx | int | 被动买小单成交量增量 |
| unactiveBidTotalVolumeDx | int | 被动买累计成交量增量 |
| unactiveOffMostVolumeDx | int | 被动卖特大单成交量增量 |
| unactiveOffBigVolumeDx | int | 被动卖大单成交量增量 |
| unactiveOffMediumVolumeDx | int | 被动卖中单成交量增量 |
| unactiveOffSmallVolumeDx | int | 被动卖小单成交量增量 |
| unactiveOffTotalVolumeDx | int | 被动卖累计成交量增量 |
| netInflowMostVolumeDx | int | 净流入超大单成交量增量 |
| netInflowBigVolumeDx | int | 净流入大单成交量增量 |
| netInflowMediumVolumeDx | int | 净流入中单成交量增量 |
| netInflowSmallVolumeDx | int | 净流入小单成交量增量 |

示例

```python
#### coding:gbk


def init(C):
    return
    

def f(data):
    print(data)

def after_init(C):
    stock_list = ["000001.SZ"]
    if 1:
        download_history_data("000001.SZ","transactioncount1d",'','')
    
    
    C.subscribe_quote("000001.SZ","transactioncount1d",callback = f)
    # C.subscribe_quote("000001.SZ","transactioncount1d")
    print(C.get_market_data_ex([],stock_list,period="transactioncount1d",start_time = "", end_time = ""))
    pass



```

```python


start simulation mode
{'000001.SZ':                    time     stime  bidNumber  offNumber   ddx  ...  \
stime                                                          ...   
20250516  1747324800000  20250516       1550       1507 -2.51  ...   
          unactiveOffTotalVolumeDx  netInflowMostVolumeDx  \
stime                                                       
20250516                    328617                      0   
          netInflowBigVolumeDx  netInflowMediumVolumeDx  \
stime                                                     
20250516                     0                        0   
          netInflowSmallVolumeDx  
stime                             
20250516                       0  [1 rows x 110 columns]}


{'000001.SZ':                    time     stime  bidNumber  offNumber          ddx  ...  \
stime                                                                 ...   
20230801  1690819200000  20230801       2191          0  12327955.00  ...   
20230802  1690905600000  20230802       2464          0  11194205.00  ...   
20230803  1690992000000  20230803       2230          0  10885057.00  ...   
20230804  1691078400000  20230804       2298          0  11119479.00  ...   
20230807  1691337600000  20230807       1995          0  16092011.00  ...   
...                 ...       ...        ...        ...          ...  ...   
20250512  1746979200000  20250512       2245          0  15021368.00  ...   
20250513  1747065600000  20250513       2020          0  15908930.00  ...   
20250514  1747152000000  20250514       2378          0  11124173.00  ...   
20250515  1747238400000  20250515       2177          0  13139036.00  ...   
20250516  1747324800000  20250516       1534       1492        -2.52  ...   

          unactiveOffTotalVolumeDx  netInflowMostVolumeDx  \
stime                                                       
20230801                         0                    716   
20230802                         0                  -1933   
20230803                         0                  -1383   
20230804                         0                   -798   
20230807                         0                   2425   
...                            ...                    ...   
20250512        455631063339761664      -5434394755989187   
20250513        459072581333417984      -7135253671964321   
20250514        463965350866714624      -6642651424095361   
20250515        454601440107692032      -2439668058552763   
20250516                    327626                      0   

          netInflowBigVolumeDx  netInflowMediumVolumeDx  \
stime                                                     
20230801                 75879                   171779   
20230802                 -5034                   276211   
20230803               -169004                   398601   
20230804                 68341                   326952   
20230807                  8207                   125727   
...                        ...                      ...   
20250512     -4763444846873791       -10501628226169660   
20250513     -3495947015496893       -10581682322706995   
20250514     -8658337684285924       -13378567106110239   
20250515     -3747962710555290       -12682859378414047   
20250516                     0                        0   

          netInflowSmallVolumeDx  
stime                             
20230801                  179228  
20230802                  184852  
20230803                  199623  
20230804                  206804  
20230807                  114136  
...                          ...  
20250512       22232073758714901  
20250513       26151815523499053  
20250514       28225223249912353  
20250515       26390287081427330  
20250516                       0  

[432 rows x 110 columns]}


```

###### #原生python

原型

```python
#### 逐笔成交统计日级
get_market_data_ex([],stock_list,period="transactioncount1d",start_time = "", end_time = "")
#### 逐步成交统计1分钟级
get_market_data_ex([],stock_list,period="transactioncount1m",start_time = "", end_time = "")

```

参数

| 参数名称 | 类型 | 描述 |
| --- | --- | --- |
| field_list | list | 数据字段列表，传空则为全部字段 |
| stock_list | list | 合约代码列表 |
| period | string | 周期 |
| start_time | string | 起始时间 |
| end_time | string | 结束时间 |
| count | int | 数据个数。默认参数，大于等于0时，若指定了start_time，end_time，此时以end_time为基准向前取count条；若start_time，end_time缺省，默认取本地数据最新的count条数据；若start_time，end_time，count都缺省时，默认取本地全部数据 |
| dividend_type | string | 除权方式 |
| fill_data | bool | 是否向后填充空缺数据 |

提示

特大单：成交金额大于或等于100万元或成交量大于或等于5000手

大单：成交金额大于或等于20万元或成交量大于或等于1000手

中单：成交金额大于或等于4万元或成交量大于或等于200手

小单：其它为小单

| 字段名 | 数据类型 | 解释 |
| --- | --- | --- |
| time | int | 时间戳 |
| bidNumber | int | 主买单总单数 |
| offNumber | int | 主卖单总单数 |
| ddx | float | 大单动向 |
| ddy | float | 涨跌动因 |
| ddz | float | 大单差分 |
| netOrder | int | 净挂单量 |
| netWithdraw | int | 净撤单量 |
| withdrawBid | int | 总撤买量 |
| withdrawOff | int | 总撤卖量 |
| bidNumberDx | int | 主买单总单数增量 |
| offNumberDx | int | 主卖单总单数增量 |
| transactionNumber | int | 成交笔数增量 |
| bidMostAmount | float | 主买特大单成交额 |
| bidBigAmount | float | 主买大单成交额 |
| bidMediumAmount | float | 主买中单成交额 |
| bidSmallAmount | float | 主买小单成交额 |
| bidTotalAmount | float | 主买累计成交额 |
| offMostAmount | float | 主卖特大单成交额 |
| offBigAmount | float | 主卖大单成交额 |
| offMediumAmount | float | 主卖中单成交额 |
| offSmallAmount | float | 主卖小单成交额 |
| offTotalAmount | float | 主卖累计成交额 |
| unactiveBidMostAmount | float | 被动买特大单成交额 |
| unactiveBidBigAmount | float | 被动买大单成交额 |
| unactiveBidMediumAmount | float | 被动买中单成交额 |
| unactiveBidSmallAmount | float | 被动买小单成交额 |
| unactiveBidTotalAmount | float | 被动买累计成交额 |
| unactiveOffMostAmount | float | 被动卖特大单成交额 |
| unactiveOffBigAmount | float | 被动卖大单成交额 |
| unactiveOffMediumAmount | float | 被动卖中单成交额 |
| unactiveOffSmallAmount | float | 被动卖小单成交额 |
| unactiveOffTotalAmount | float | 被动卖累计成交额 |
| netInflowMostAmount | float | 净流入超大单成交额 |
| netInflowBigAmount | float | 净流入大单成交额 |
| netInflowMediumAmount | float | 净流入中单成交额 |
| netInflowSmallAmount | float | 净流入小单成交额 |
| bidMostVolume | int | 主买特大单成交量 |
| bidBigVolume | int | 主买大单成交量 |
| bidMediumVolume | int | 主买中单成交量 |
| bidSmallVolume | int | 主买小单成交量 |
| bidTotalVolume | int | 主买累计成交量 |
| offMostVolume | int | 主卖特大单成交量 |
| offBigVolume | int | 主卖大单成交量 |
| offMediumVolume | int | 主卖中单成交量 |
| offSmallVolume | int | 主卖小单成交量 |
| offTotalVolume | int | 主卖累计成交量 |
| unactiveBidMostVolume | int | 被动买特大单成交量 |
| unactiveBidBigVolume | int | 被动买大单成交量 |
| unactiveBidMediumVolume | int | 被动买中单成交量 |
| unactiveBidSmallVolume | int | 被动买小单成交量 |
| unactiveBidTotalVolume | int | 被动买累计成交量 |
| unactiveOffMostVolume | int | 被动卖特大单成交量 |
| unactiveOffBigVolume | int | 被动卖大单成交量 |
| unactiveOffMediumVolume | int | 被动卖中单成交量 |
| unactiveOffSmallVolume | int | 被动卖小单成交量 |
| unactiveOffTotalVolume | int | 被动卖累计成交量 |
| netInflowMostVolume | int | 净流入超大单成交量 |
| netInflowBigVolume | int | 净流入大单成交量 |
| netInflowMediumVolume | int | 净流入中单成交量 |
| netInflowSmallVolume | int | 净流入小单成交量 |
| bidMostAmountDx | float | 主买特大单成交额增量 |
| bidBigAmountDx | float | 主买大单成交额增量 |
| bidMediumAmountDx | float | 主买中单成交额增量 |
| bidSmallAmountDx | float | 主买小单成交额增量 |
| bidTotalAmountDx | float | 主买累计成交额增量 |
| offMostAmountDx | float | 主卖特大单成交额增量 |
| offBigAmountDx | float | 主卖大单成交额增量 |
| offMediumAmountDx | float | 主卖中单成交额增量 |
| offSmallAmountDx | float | 主卖小单成交额增量 |
| offTotalAmountDx | float | 主卖累计成交额增量 |
| unactiveBidMostAmountDx | float | 被动买特大单成交额增量 |
| unactiveBidBigAmountDx | float | 被动买大单成交额增量 |
| unactiveBidMediumAmountDx | float | 被动买中单成交额增量 |
| unactiveBidSmallAmountDx | float | 被动买小单成交额增量 |
| unactiveBidTotalAmountDx | float | 被动买累计成交额增量 |
| unactiveOffMostAmountDx | float | 被动卖特大单成交额增量 |
| unactiveOffBigAmountDx | float | 被动卖大单成交额增量 |
| unactiveOffMediumAmountDx | float | 被动卖中单成交额增量 |
| unactiveOffSmallAmountDx | float | 被动卖小单成交额增量 |
| unactiveOffTotalAmountDx | float | 被动卖累计成交额增量 |
| netInflowMostAmountDx | float | 净流入超大单成交额增量 |
| netInflowBigAmountDx | float | 净流入大单成交额增量 |
| netInflowMediumAmountDx | float | 净流入中单成交额增量 |
| netInflowSmallAmountDx | float | 净流入小单成交额增量 |
| bidMostVolumeDx | int | 主买特大单成交量增量 |
| bidBigVolumeDx | int | 主买大单成交量增量 |
| bidMediumVolumeDx | int | 主买中单成交量增量 |
| bidSmallVolumeDx | int | 主买小单成交量增量 |
| bidTotalVolumeDx | int | 主买累计成交量增量 |
| offMostVolumeDx | int | 主卖特大单成交量增量 |
| offBigVolumeDx | int | 主卖大单成交量增量 |
| offMediumVolumeDx | int | 主卖中单成交量增量 |
| offSmallVolumeDx | int | 主卖小单成交量增量 |
| offTotalVolumeDx | int | 主卖累计成交量增量 |
| unactiveBidMostVolumeDx | int | 被动买特大单成交量增量 |
| unactiveBidBigVolumeDx | int | 被动买大单成交量增量 |
| unactiveBidMediumVolumeDx | int | 被动买中单成交量增量 |
| unactiveBidSmallVolumeDx | int | 被动买小单成交量增量 |
| unactiveBidTotalVolumeDx | int | 被动买累计成交量增量 |
| unactiveOffMostVolumeDx | int | 被动卖特大单成交量增量 |
| unactiveOffBigVolumeDx | int | 被动卖大单成交量增量 |
| unactiveOffMediumVolumeDx | int | 被动卖中单成交量增量 |
| unactiveOffSmallVolumeDx | int | 被动卖小单成交量增量 |
| unactiveOffTotalVolumeDx | int | 被动卖累计成交量增量 |
| netInflowMostVolumeDx | int | 净流入超大单成交量增量 |
| netInflowBigVolumeDx | int | 净流入大单成交量增量 |
| netInflowMediumVolumeDx | int | 净流入中单成交量增量 |
| netInflowSmallVolumeDx | int | 净流入小单成交量增量 |

返回

返回一个 {stock_code:pd.DataFrame} 结构的dict对象，默认的列索引为取得的全部字段. 如果给定了fields参数, 则列索引与给定的fields对应.

示例

```python
from xtquant import xtdata

#### 获取历史数据前，请确保已经下载历史数据
xtdata.download_history_data("000001.SZ",period="transactioncount1d")
xtdata.download_history_data("000582.SZ",period="transactioncount1d")

#### 获取一只股票在一个时间段内的资金流量数据
data1 = xtdata.get_market_data_ex([],["000001.SZ"],period="transactioncount1d",start_time = "20230101", end_time = "20230109")

#### 获取多只股票在一个时间段内的资金流向数据
data2 = xtdata.get_market_data_ex([],["000001.SZ","000582.SZ"],period="transactioncount1d",start_time = "20230101", end_time = "20231009")
#### 获取多只股票在某一天的资金流向数据
data3 = xtdata.get_market_data_ex([],["000001.SZ","000582.SZ"],period="transactioncount1d",start_time = "20231009", end_time = "20231009")


```

```python
{'000001.SZ':                          time  bidNumber  bidMostVolume  bidBigVolume  \
 20230919000000  1695052800000        984          69117         44872   
 20230921000000  1695225600000        895         108902         83679   
 20230925000000  1695571200000       1623         231467         74114   
 20230926000000  1695657600000       2062          67169         55677   
 20230927000000  1695744000000       2009          58878         62465   
 
                 bidMediumVolume  bidSmallVolume  offNumber  offMostVolume  \
 20230919000000            26438            6501       1967          85488   
 20230921000000            35465            3924        983         229549   
 20230925000000            43191           10924       2505         187342   
 20230926000000            51364           17352       2249         116657   
 20230927000000            56459           14777       1309          81739   
 
                 offBigVolume  offMediumVolume  ...  unactiveOffMediumVolume  \
 20230919000000         59203            59738  ...                    26438   
 20230921000000         86736            32368  ...                    35465   
 20230925000000        122762            72830  ...                    43191   
 20230926000000         60107            56529  ...                    51364   
 20230927000000         45153            35564  ...                    56459   
 
                 unactiveOffSmallVolume  unactiveBidMostAmount  \
 20230919000000                    6501             95675555.0   
 20230921000000                    3924            254330642.0   
 20230925000000                   10924            210680989.0   
 20230926000000                   17352            130480050.0   
 20230927000000                   14777             91271341.0   
 
                 unactiveBidBigAmount  unactiveBidMediumAmount  \
 20230919000000            66298552.0               66894672.0   
 20230921000000            96037439.0               35829510.0   
 20230925000000           138055328.0               81832159.0   
 20230926000000            67243196.0               63224375.0   
 20230927000000            50446231.0               39734344.0   
 
                 unactiveBidSmallAmount  unactiveOffMostAmount  \
 20230919000000              15027131.0             77417455.0   
 20230921000000               6162863.0            120659362.0   
 20230925000000              20874412.0            260444433.0   
 20230926000000              22504832.0             75270646.0   
 20230927000000               9942591.0             65804316.0   
 
                 unactiveOffBigAmount  unactiveOffMediumAmount  \
 20230919000000            50235300.0               29606244.0   
 20230921000000            92703643.0               39276977.0   
 20230925000000            83333817.0               48529084.0   
 20230926000000            62328071.0               57432804.0   
 20230927000000            69814571.0               63092343.0   
 
                 unactiveOffSmallAmount  
 20230919000000               7278898.0  
 20230921000000               4345184.0  
 20230925000000              12272276.0  
 20230926000000              19401833.0  
 20230927000000              16510431.0  
 
 [5 rows x 47 columns]}

```

```python
{'000001.SZ':                          time  bidNumber  bidMostVolume  bidBigVolume  \
 20230919000000  1695052800000        984          69117         44872   
 20230921000000  1695225600000        895         108902         83679   
 20230925000000  1695571200000       1623         231467         74114   
 20230926000000  1695657600000       2062          67169         55677   
 20230927000000  1695744000000       2009          58878         62465   
 
                 bidMediumVolume  bidSmallVolume  offNumber  offMostVolume  \
 20230919000000            26438            6501       1967          85488   
 20230921000000            35465            3924        983         229549   
 20230925000000            43191           10924       2505         187342   
 20230926000000            51364           17352       2249         116657   
 20230927000000            56459           14777       1309          81739   
 
                 offBigVolume  offMediumVolume  ...  unactiveOffMediumVolume  \
 20230919000000         59203            59738  ...                    26438   
 20230921000000         86736            32368  ...                    35465   
 20230925000000        122762            72830  ...                    43191   
 20230926000000         60107            56529  ...                    51364   
 20230927000000         45153            35564  ...                    56459   
 
                 unactiveOffSmallVolume  unactiveBidMostAmount  \
 20230919000000                    6501             95675555.0   
 20230921000000                    3924            254330642.0   
 20230925000000                   10924            210680989.0   
 20230926000000                   17352            130480050.0   
 20230927000000                   14777             91271341.0   
 
                 unactiveBidBigAmount  unactiveBidMediumAmount  \
 20230919000000            66298552.0               66894672.0   
 20230921000000            96037439.0               35829510.0   
 20230925000000           138055328.0               81832159.0   
 20230926000000            67243196.0               63224375.0   
 20230927000000            50446231.0               39734344.0   
 
                 unactiveBidSmallAmount  unactiveOffMostAmount  \
 20230919000000              15027131.0             77417455.0   
 20230921000000               6162863.0            120659362.0   
 20230925000000              20874412.0            260444433.0   
 20230926000000              22504832.0             75270646.0   
 20230927000000               9942591.0             65804316.0   
 
                 unactiveOffBigAmount  unactiveOffMediumAmount  \
 20230919000000            50235300.0               29606244.0   
 20230921000000            92703643.0               39276977.0   
 20230925000000            83333817.0               48529084.0   
 20230926000000            62328071.0               57432804.0   
 20230927000000            69814571.0               63092343.0   
 
                 unactiveOffSmallAmount  
 20230919000000               7278898.0  
 20230921000000               4345184.0  
 20230925000000              12272276.0  
 20230926000000              19401833.0  
 20230927000000              16510431.0  
 
 [5 rows x 47 columns],
 '000582.SZ':                          time  bidNumber  bidMostVolume  bidBigVolume  \
 20231009000000  1696780800000       1235           1822          7834   
 
                 bidMediumVolume  bidSmallVolume  offNumber  offMostVolume  \
 20231009000000            13594           11220       1158              0   
 
                 offBigVolume  offMediumVolume  ...  unactiveOffMediumVolume  \
 20231009000000         13378            19074  ...                    13594   
 
                 unactiveOffSmallVolume  unactiveBidMostAmount  \
 20231009000000                   11220                    0.0   
 
                 unactiveBidBigAmount  unactiveBidMediumAmount  \
 20231009000000            10446929.0               14883956.0   
 
                 unactiveBidSmallAmount  unactiveOffMostAmount  \
 20231009000000               9972652.0              1419544.0   
 
                 unactiveOffBigAmount  unactiveOffMediumAmount  \
 20231009000000             6119272.0               10617787.0   
 
                 unactiveOffSmallAmount  
 20231009000000               8753931.0  
 
 [1 rows x 47 columns]}

```

```python
{'000582.SZ':                          time  bidNumber  bidMostVolume  bidBigVolume  \
 20231009000000  1696780800000       1235           1822          7834   
 
                 bidMediumVolume  bidSmallVolume  offNumber  offMostVolume  \
 20231009000000            13594           11220       1158              0   
 
                 offBigVolume  offMediumVolume  ...  unactiveOffMediumVolume  \
 20231009000000         13378            19074  ...                    13594   
 
                 unactiveOffSmallVolume  unactiveBidMostAmount  \
 20231009000000                   11220                    0.0   
 
                 unactiveBidBigAmount  unactiveBidMediumAmount  \
 20231009000000            10446929.0               14883956.0   
 
                 unactiveBidSmallAmount  unactiveOffMostAmount  \
 20231009000000               9972652.0              1419544.0   
 
                 unactiveOffBigAmount  unactiveOffMediumAmount  \
 20231009000000             6119272.0               10617787.0   
 
                 unactiveOffSmallAmount  
 20231009000000               8753931.0  
 
 [1 rows x 47 columns],
 '000001.SZ':                          time  bidNumber  bidMostVolume  bidBigVolume  \
 20231009000000  1696780800000       1720         124493         91717   
 
                 bidMediumVolume  bidSmallVolume  offNumber  offMostVolume  \
 20231009000000            52939           12295       2691         193122   
 
                 offBigVolume  offMediumVolume  ...  unactiveOffMediumVolume  \
 20231009000000        120549            79591  ...                    52939   
 
                 unactiveOffSmallVolume  unactiveBidMostAmount  \
 20231009000000                   12295            214620203.0   
 
                 unactiveBidBigAmount  unactiveBidMediumAmount  \
 20231009000000           133821821.0               88366888.0   
 
                 unactiveBidSmallAmount  unactiveOffMostAmount  \
 20231009000000              23450520.0            138450770.0   
 
                 unactiveOffBigAmount  unactiveOffMediumAmount  \
 20231009000000           101823002.0               58774037.0   
 
                 unactiveOffSmallAmount  
 20231009000000              13652109.0  
 
 [1 rows x 47 columns]}


```

##### #获取股票订单流数据

获取股票在某个价位的订单数量

提示

1.该数据通过get_market_data和get_market_data_ex接口获取，period参数选择orderflow1m或者orderflow1d2.获取历史数据前需要先用download_history_data下载历史数据，订单流数据仅提供orderflow1m周期数据下载，其他周期的订单流数据都是通过1m周期合成的3.订单流版 权限数据在新窗口打开

###### #内置python

原型

```python

#### 一分钟订单流
C.get_market_data_ex([],stock_list,period="orderflow1m",start_time = "", end_time = "")
#### 1d订单流
C.get_market_data_ex([],stock_list,period="orderflow1d",start_time = "", end_time = "")


```

参数除period参数需指定为orderflow1m或者orderflow1d外，其余参数与ContextInfo.get_market_data_ex在新窗口打开一致

返回值

示例

```python

#### coding:gbk
def init(C):
    return
    
def f(data):
    print(data)

def after_init(C):
    stock_list = ["000001.SZ"]
    if 1:
        download_history_data("000001.SZ","orderflow1m",'','')
    
    
    C.subscribe_quote("000001.SZ","orderflow1m",callback = f)
    # C.subscribe_quote("000001.SZ","transactioncount1d")
    print(C.get_market_data_ex([],stock_list,period="orderflow1m",start_time = "", end_time = "",count = 1))



```

```python

start simulation mode
{'000001.SZ':                     buyNum          price sellNum           stime  \
stime                                                               
20240315150000  [0, 82724]  [10.58, 10.6]  [0, 0]  20240315150000   

                         time  
stime                          
20240315150000  1710486000000  }
buyNum         [0, 82724]
price       [10.58, 10.6]
sellNum            [0, 0]
stime      20240315150000
time        1710486000000
Name: 20240315150000, dtype: object



```

###### #原生pytrhon

```python
from xtquant import xtdata
#### 订单流数据仅提供1m周期数据下载，其他周期的订单流数据都是通过1m周期合成的
period = "orderflow1m"
#### 下载000001.SZ的1m订单流数据
xtdata.download_history_data("000001.SZ",period=period)
#### 获取000001.SZ的1m订单流数据
xtdata.get_market_data_ex([],["000001.SZ"],period=period)["000001.SZ"]

```

参数

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| field | list | 数据字段，详情见下方field字段表 |
| stock_list | list | 合约代码列表 |
| period | str | 订单流数据周期——orderflow1m, orderflow5m, orderflow15m, orderflow30m, orderflow1h, orderflow1d |
| start_time | str | 数据起始时间，格式为 %Y%m%d 或 %Y%m%d%H%M%S，填""为获取历史最早一天 |
| end_time | str | 数据结束时间，格式为 %Y%m%d 或 %Y%m%d%H%M%S ，填""为截止到最新一天 |
| count | int | 数据个数 |
| dividend_type | str | 除权方式 |
| fill_data | bool | 是否填充数据 |

| field | 数据类型 | 含义 |
| --- | --- | --- |
| time | str | 时间 |
| price | str | 价格段 |
| buyNum | str | 各价格对应的买方订单量 |
| sellNum | str | 各价格对应的卖方订单量 |

| period | 数据类型 | 含义 |
| --- | --- | --- |
| orderflow1m | str | 1m周期订单流数据 |
| orderflow5m | str | 5m周期订单流数据 |
| orderflow15m | str | 15m周期订单流数据 |
| orderflow30m | str | 30m周期订单流数据 |
| orderflow1h | str | 1h周期订单流数据 |
| orderflow1d | str | 1d周期订单流数据 |

返回值返回一个 {stock_code:pd.DataFrame} 结构的dict对象，默认的列索引为取得的全部字段. 如果给定了fields参数, 则列索引与给定的fields对应.

示例

```python
#### 下载000001.SZ的orderflow1m，以获取历史数据
#### orderflow仅提供1m周期进行下载，其他周期皆在系统底层通过1m订单流数据进行合成给出
xtdata.download_history_data("000001.SZ",period="orderflow1m")


#### 获取000001.SZ，1m订单流数据
period = "orderflow1m"
data1 = xtdata.get_market_data_ex([],["000001.SZ"],period=period)["000001.SZ"]

#### 获取000001.SZ, 5m订单流数据
period = "orderflow5m"
data2 = xtdata.get_market_data_ex([],["000001.SZ"],period=period)["000001.SZ"]

#### 获取000001.SZ 1d订单流数据
period = "orderflow1d"
data3 = xtdata.get_market_data_ex([],["000001.SZ"],period=period)["000001.SZ"]

#### 订阅实时000001.SZ 1m订单流数据
period = "orderflow1m"

#### 进行数据订阅
xtdata.subscribe_quote("000001.SZ", period = period)
#### 获取订阅后的实时数据
data4 = xtdata.get_market_data_ex([],["000001.SZ"],period=period)["000001.SZ"]

print(data1)
print(data2)
print(data3)

print(data4)

```

```python
	time	price	buyNum	sellNum
20230324093000	1679621400000	[12.85]	[4230]	[0]
20230324093100	1679621460000	[12.790000000000001, 12.8, 12.81, 12.82, 12.83...	[888, 453, 769, 2536, 0, 1854, 1722]	[837, 3372, 1525, 6121, 575, 3324, 0]
20230324093200	1679621520000	[12.77, 12.780000000000001, 12.790000000000001...	[0, 3267, 5211, 318]	[1843, 1505, 3051, 197]
20230324093300	1679621580000	[12.780000000000001, 12.790000000000001, 12.8]	[0, 5552, 107]	[3990, 1539, 0]
20230324093400	1679621640000	[12.8, 12.81]	[889, 1728]	[852, 1611]
...	...	...	...	...
20231026134900	1698299340000	[10.36, 10.370000000000001, 10.38]	[0, 255, 353]	[15, 140, 0]
20231026135000	1698299400000	[10.370000000000001, 10.38]	[0, 596]	[3106, 0]
20231026135100	1698299460000	[10.370000000000001, 10.38]	[0, 608]	[175, 0]
20231026135200	1698299520000	[10.370000000000001, 10.38]	[0, 944]	[667, 0]
20231026135300	1698299580000	[10.370000000000001, 10.38]	[0, 160]	[106, 0]
34396 rows × 4 columns


```

```python
	time	price	buyNum	sellNum
20230324093500	1679621700000	[12.77, 12.780000000000001, 12.790000000000001...	[0, 3267, 11651, 1767, 4135, 3092, 0, 1854, 5952]	[1843, 5495, 5427, 4580, 4744, 6121, 575, 3324...
20230324094000	1679622000000	[12.81, 12.82, 12.83, 12.84, 12.85, 12.86]	[3515, 603, 4610, 5587, 3346, 158]	[3358, 2884, 4953, 1099, 61, 0]
20230324094500	1679622300000	[12.790000000000001, 12.8, 12.81, 12.82, 12.83...	[0, 322, 3573, 526, 604, 935, 1270]	[964, 11150, 2242, 4940, 1407, 517, 0]
20230324095000	1679622600000	[12.77, 12.780000000000001, 12.790000000000001...	[935, 11904, 119, 754, 2892]	[6065, 6067, 4771, 5898, 0]
20230324095500	1679622900000	[12.780000000000001, 12.790000000000001, 12.8,...	[300, 1229, 6217, 197]	[739, 4098, 858, 0]
...	...	...	...	...
20231026110500	1698289500000	[10.32, 10.33, 10.34]	[0, 1318, 264]	[3, 9260, 0]
20231026111000	1698289800000	[10.33, 10.34]	[0, 1880]	[4062, 0]
20231026111500	1698290100000	[10.33, 10.34]	[0, 1965]	[1729, 0]
20231026112000	1698290400000	[10.33, 10.34, 10.35, 10.36]	[0, 1414, 5373, 257]	[1309, 2367, 775, 0]
20231026112500	1698290700000	[10.33, 10.34, 10.35]	[0, 1077, 258]	[487, 499, 0]
6839 rows × 4 columns

```

```python
	time	price	buyNum	sellNum
20230324000000	1679587200000	[12.77, 12.780000000000001, 12.790000000000001...	[935, 17170, 22882, 27895, 62600, 53273, 39324...	[8938, 27896, 31737, 80764, 68784, 68695, 2731...
20230327000000	1679846400000	[12.47, 12.48, 12.49, 12.5, 12.51, 12.52, 12.5...	[0, 8792, 4885, 4997, 50228, 57248, 31828, 348...	[915, 24135, 25945, 30326, 82575, 40025, 32308...
20230328000000	1679932800000	[12.55, 12.56, 12.57, 12.58, 12.59, 12.6, 12.6...	[0, 2411, 2096, 8403, 17269, 13652, 30554, 201...	[2002, 5320, 11049, 10937, 16325, 26177, 26658...
20230329000000	1680019200000	[12.52, 12.530000000000001, 12.540000000000001...	[0, 5689, 49134, 29969, 16598, 15290, 23969, 1...	[16122, 54360, 33434, 13624, 30877, 22648, 264...
20230330000000	1680105600000	[12.41, 12.42, 12.43, 12.44, 12.45000000000000...	[0, 19093, 24669, 16814, 9488, 7165, 9891, 109...	[7093, 37216, 34430, 13969, 12035, 11947, 1369...
...	...	...	...	...
20231020000000	1697731200000	[10.52, 10.53, 10.540000000000001, 10.55, 10.5...	[419, 13251, 17713, 12059, 6547, 14152, 17650,...	[5527, 2180, 5684, 4222, 8746, 20424, 22532, 4...
20231023000000	1697990400000	[10.43, 10.44, 10.450000000000001, 10.46, 10.4...	[0, 11496, 18358, 23063, 24492, 14307, 7609, 2...	[11067, 15592, 21853, 16322, 26661, 14717, 256...
20231024000000	1698076800000	[10.44, 10.450000000000001, 10.46, 10.47, 10.4...	[0, 7838, 11767, 11598, 10783, 8160, 7532, 223...	[6030, 15551, 17457, 7944, 12948, 3154, 17360,...
20231025000000	1698163200000	[10.36, 10.370000000000001, 10.38, 10.39, 10.4...	[0, 30043, 48101, 93420, 77355, 58783, 34336, ...	[15876, 59255, 135796, 82676, 96175, 51600, 32...
20231026000000	1698249600000	[10.31, 10.32, 10.33, 10.34, 10.35, 10.36, 10....	[2314, 3430, 13070, 30194, 45518, 29091, 40124...	[16564, 3579, 42438, 42624, 26508, 26492, 1297...
143 rows × 4 columns

```

```python
	time	price	buyNum	sellNum
20230324093000	1679621400000	[12.85]	[4230]	[0]
20230324093100	1679621460000	[12.790000000000001, 12.8, 12.81, 12.82, 12.83...	[888, 453, 769, 2536, 0, 1854, 1722]	[837, 3372, 1525, 6121, 575, 3324, 0]
20230324093200	1679621520000	[12.77, 12.780000000000001, 12.790000000000001...	[0, 3267, 5211, 318]	[1843, 1505, 3051, 197]
20230324093300	1679621580000	[12.780000000000001, 12.790000000000001, 12.8]	[0, 5552, 107]	[3990, 1539, 0]
20230324093400	1679621640000	[12.8, 12.81]	[889, 1728]	[852, 1611]
...	...	...	...	...
20231026134100	1698298860000	[10.36, 10.370000000000001]	[0, 11]	[44, 0]
20231026134200	1698298920000	[10.36, 10.370000000000001]	[0, 206]	[86, 0]
20231026134300	1698298980000	[10.36, 10.370000000000001]	[0, 0]	[78, 0]
20231026134400	1698299040000	[10.36, 10.370000000000001]	[0, 33]	[291, 0]
20231026134500	1698299100000	[10.36]	[0]	[14]

```

##### #获取问董秘数据

提示

1.该数据通过get_market_data_ex接口获取,周期需填写为interactiveqa2.获取数据前需要先用download_history_data下载历史数据3.VIP 权限数据在新窗口打开

###### #原生python

```python
from xtquant import xtdata
xtdata.get_market_data_ex(field_list,stock_list,period='interactiveqa')

```

参数

除period 需填写为interactiveqa外，其余参数参考get_market_data_ex

返回值

返回一个 {stock_code:pd.DataFrame} 结构的dict对象

示例

```python

from xtquant import xtdata
xtdata.download_history_data("000001.SZ",period="interactiveqa")
data = xtdata.get_market_data_ex([],["000001.SZ"],period="interactiveqa")
print(data)

```

```python
{'000001.SZ':              time                 问答编号           问题时间  \
 0   1688572800000  1477967097550430208  1686794016000   
 1   1688572800001  1481018439885479936  1687149238000   
 2   1688572800002  1486238955455750144  1687756986000   
 3   1688572800003  1492863495831379968  1688528184000   
 4   1688572800004  1480984724391051264  1687145313000   
 ..            ...                  ...            ...   
 87  1700150400004  1587992657604898816  1699602677000   
 88  1700150400005  1588473238651199488  1699658624000   
 89  1700150400006  1589974656269893632  1699833412000   
 90  1700150400007  1591562814916870144  1700018297000   
 91  1700150400008  1592406612781776897  1700116529000   
 
                                                  问题内容           回答时间  \
 0                                   公司认为经营银行的长期主义是什么？  1688605558000   
 1                                        请问现在的股东人数是多少  1688605821000   
 2                             贵公司分红率为什么这么低，是否可以加大分红比率  1688606076000   
 3                  建议平安私有化平安银行，这样的估值没有必要留在资本市场，平安也受益。  1688606100000   
 4                            公司手续费佣金收入年年下降，有没有什么办法改善？  1688606510000   
 ..                                                ...            ...   
 87  贵公司的营业收入增速已经开始负增长，行业进入增长停滞的状态，行业逐步趋向成熟。为什么分红率相...  1700187933000   
 88  前两年买了一点公司股票，后来看董秘说要珍惜十四元的平安银行，现重仓贵司亏损重大！公司的分红率...  1700187940000   
 89  你好:公司股价长期低于每股未分配利润11.2463元（2023三季报）,作为公司老股东小股东...  1700187948000   
 90                               请问公司最近三年在外地的投资项目有哪些？  1700188768000   
 91            董秘好！请问：银行资本新规，对平安银行资本充足率，会产生正面影响还是负面影响？  1700188844000   
 
                                                  回答内容  
 0   本行以“中国最卓越、全球领先的智能化零售银行”为战略目标，坚持“科技引领、零售突破、对公做精...  
 1          您好，截至2023年一季度末，本行股东总户数为506,867户。感谢您对我行的关注。  
 2   您好！本行于2021年4月8日召开的2020年年度股东大会审议通过了《平安银行股份有限公司2...  
 3                                       感谢您对我行的关注和建议。  
 4   2022年，本集团手续费及佣金净收入302.08亿元，主要受宏观环境等因素影响，未来，本行将...  
 ..                                                ...  
 87                                      您好，感谢您的建议与关注。  
 88                                      您好，感谢您的建议与关注。  
 89                                      您好，感谢您的建议与关注。  
 90  您好，本行是一家全国性股份制商业银行。截至2023年9月末，本行共有109家分行（含香港分行...  
 91  您好，截至2023年9月末，得益于净利润增长、资本精细化管理等因素，本行核心一级资本充足率、...  
 
 [92 rows x 6 columns]}


```

##### #获取交易日历

获取历史和未来日历数据

###### #内置python

调用方法

```python
get_trading_calendar(market,start_time='',end_time='')

```

参数

| 参数名称 | 类型 | 描述 |
| --- | --- | --- |
| market | str | 市场，如 'SH' |
| start_time | str | 起始时间，如 '20170101' |
| end_time | str | 结束时间，如 '20180101' |

返回值

示例

```python
#### coding:gbk
def init(C):
    return
def after_init(C):
    print(get_trading_calendar('SZ','20230103','20240103'))

```

```python
['20230103', '20230104', '20230105', '20230106', '20230109', '20230110', '20230111', '20230112', '20230113', '20230116', '20230117', '20230118', '20230119', '20230120', '20230130', '20230131', '20230201', '20230202', '20230203', '20230206', '20230207', '20230208', '20230209', '20230210', '20230213', '20230214', '20230215', '20230216', '20230217', '20230220', '20230221', '20230222', '20230223', '20230224', '20230227', '20230228', '20230301', '20230302', '20230303', '20230306', '20230307', '20230308', '20230309', '20230310', '20230313', '20230314', '20230315', '20230316', '20230317', '20230320', '20230321', '20230322', '20230323', '20230324', '20230327', '20230328', '20230329', '20230330', '20230331', '20230403', '20230404', '20230406', '20230407', '20230410', '20230411', '20230412', '20230413', '20230414', '20230417', '20230418', '20230419', '20230420', '20230421', '20230424', '20230425', '20230426', '20230427', '20230428', '20230504', '20230505', '20230508', '20230509', '20230510', '20230511', '20230512', '20230515', '20230516', '20230517', '20230518', '20230519', '20230522', '20230523', '20230524', '20230525', '20230526', '20230529', '20230530', '20230531', '20230601', '20230602', '20230605', '20230606', '20230607', '20230608', '20230609', '20230612', '20230613', '20230614', '20230615', '20230616', '20230619', '20230620', '20230621', '20230626', '20230627', '20230628', '20230629', '20230630', '20230703', '20230704', '20230705', '20230706', '20230707', '20230710', '20230711', '20230712', '20230713', '20230714', '20230717', '20230718', '20230719', '20230720', '20230721', '20230724', '20230725', '20230726', '20230727', '20230728', '20230731', '20230801', '20230802', '20230803', '20230804', '20230807', '20230808', '20230809', '20230810', '20230811', '20230814', '20230815', '20230816', '20230817', '20230818', '20230821', '20230822', '20230823', '20230824', '20230825', '20230828', '20230829', '20230830', '20230831', '20230901', '20230904', '20230905', '20230906', '20230907', '20230908', '20230911', '20230912', '20230913', '20230914', '20230915', '20230918', '20230919', '20230920', '20230921', '20230922', '20230925', '20230926', '20230927', '20230928', '20231009', '20231010', '20231011', '20231012', '20231013', '20231016', '20231017', '20231018', '20231019', '20231020', '20231023', '20231024', '20231025', '20231026', '20231027', '20231030', '20231031', '20231101', '20231102', '20231103', '20231106', '20231107', '20231108', '20231109', '20231110', '20231113', '20231114', '20231115', '20231116', '20231117', '20231120', '20231121', '20231122', '20231123', '20231124', '20231127', '20231128', '20231129', '20231130', '20231201', '20231204', '20231205', '20231206', '20231207', '20231208', '20231211', '20231212', '20231213', '20231214', '20231215', '20231218', '20231219', '20231220', '20231221', '20231222', '20231225', '20231226', '20231227', '20231228', '20231229', '20240102', '20240103']


```

###### #原生python

调用方法

```python
#### 下载交易日历数据
xtdata.download_holiday_data()
#### 返回获取的交易日历 
result = xtdata.get_trading_calendar(market, start_time , end_time )


```

参数

| 参数名称 | 类型 | 描述 |
| --- | --- | --- |
| market | str | 市场，如 'SH' |
| start_time | str | 起始时间，如 '20170101' |
| end_time | str | 结束时间，如 '20180101' |

返回值

示例

```python
#### coding:utf-8
from xtquant import xtdata
import time

#### 下载交易日历数据
xtdata.download_holiday_data()
#### 获取交易日
start_time =  time.strftime("%Y%m%d") # 起始日期
end_time = time.strftime("%Y") + '1231' #结束日期,这里我用time函数自动计算年,格式生成'20241231'
#### 返回获取的交易日历 
result = xtdata.get_trading_calendar('SH', start_time , end_time )
print(result)


```

```python
['20240109', '20240110', '20240111', '20240112', '20240115', '20240116', '20240117', '20240118', '20240119', '20240122', '20240123', '20240124', '20240125', '20240126', '20240129', '20240130', '20240131', '20240201', '20240202', '20240205', '20240206', '20240207', '20240208', '20240219', '20240220', '20240221', '20240222', '20240223', '20240226', '20240227', '20240228', '20240229', '20240301', '20240304', '20240305', '20240306', '20240307', '20240308', '20240311', '20240312', '20240313', '20240314', '20240315', '20240318', '20240319', '20240320', '20240321', '20240322', '20240325', '20240326', '20240327', '20240328', '20240329', '20240401', '20240402', '20240403', '20240408', '20240409', '20240410', '20240411', '20240412', '20240415', '20240416', '20240417', '20240418', '20240419', '20240422', '20240423', '20240424', '20240425', '20240426', '20240429', '20240430', '20240506', '20240507', '20240508', '20240509', '20240510', '20240513', '20240514', '20240515', '20240516', '20240517', '20240520', '20240521', '20240522', '20240523', '20240524', '20240527', '20240528', '20240529', '20240530', '20240531', '20240603', '20240604', '20240605', '20240606', '20240607', '20240611', '20240612', '20240613', '20240614', '20240617', '20240618', '20240619', '20240620', '20240621', '20240624', '20240625', '20240626', '20240627', '20240628', '20240701', '20240702', '20240703', '20240704', '20240705', '20240708', '20240709', '20240710', '20240711', '20240712', '20240715', '20240716', '20240717', '20240718', '20240719', '20240722', '20240723', '20240724', '20240725', '20240726', '20240729', '20240730', '20240731', '20240801', '20240802', '20240805', '20240806', '20240807', '20240808', '20240809', '20240812', '20240813', '20240814', '20240815', '20240816', '20240819', '20240820', '20240821', '20240822', '20240823', '20240826', '20240827', '20240828', '20240829', '20240830', '20240902', '20240903', '20240904', '20240905', '20240906', '20240909', '20240910', '20240911', '20240912', '20240913', '20240918', '20240919', '20240920', '20240923', '20240924', '20240925', '20240926', '20240927', '20240930', '20241008', '20241009', '20241010', '20241011', '20241014', '20241015', '20241016', '20241017', '20241018', '20241021', '20241022', '20241023', '20241024', '20241025', '20241028', '20241029', '20241030', '20241031', '20241101', '20241104', '20241105', '20241106', '20241107', '20241108', '20241111', '20241112', '20241113', '20241114', '20241115', '20241118', '20241119', '20241120', '20241121', '20241122', '20241125', '20241126', '20241127', '20241128', '20241129', '20241202', '20241203', '20241204', '20241205', '20241206', '20241209', '20241210', '20241211', '20241212', '20241213', '20241216', '20241217', '20241218', '20241219', '20241220', '20241223', '20241224', '20241225', '20241226', '20241227', '20241230', '20241231']


```

##### #获取龙虎榜数据

获取指定日期区间内的龙虎榜数据

```python
C.get_longhubang(stock_list, startTime, endTime)

```

参数

| 参数名称 | 类型 | 描述 |
| --- | --- | --- |
| stock_list | list | 股票列表，如 ['600000.SH', '600036.SH'] |
| startTime | str | 起始时间，如 '20170101' |
| endTime | str | 结束时间，如 '20180101' |

返回值

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| reason | str | 上榜原因 |
| close | float | 收盘价 |
| spreadRate | float | 涨跌幅 |
| TurnoverVolune | float | 成交量 |
| Turnover_Amount | float | 成交金额 |
| buyTraderBooth | pandas.DataFrame | 买方席位 |
| sellTraderBooth | pandas.DataFrame | 卖方席位 |

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| traderName | str | 交易营业部名称 |
| buyAmount | float | 买入金额 |
| buyPercent | float | 买入金额占总成交占比 |
| sellAmount | float | 卖出金额 |
| sellPercent | float | 卖出金额占总成交占比 |
| totalAmount | float | 该席位总成交金额 |
| rank | int | 席位排行 |
| direction | int | 买卖方向 |

示例

```python
#### coding:gbk

def init(C):
    return

def handlebar(C):
    print(C.get_longhubang(['000002.SZ'],'20100101','20180101'))

```

```python
 stockCode stockName                 date                  reason  \
0   000002.SZ       万科Ａ  2010-12-21 00:00:00        日价格涨幅偏离值达7%以上的证券   
1   000002.SZ       万科Ａ  2013-01-21 00:00:00        日价格涨幅偏离值达7%以上的证券   
2   000002.SZ       万科Ａ  2013-06-28 00:00:00        日价格涨幅偏离值达7%以上的证券   
3   000002.SZ       万科Ａ  2014-12-31 00:00:00        日价格涨幅偏离值达7%以上的证券   
4   000002.SZ       万科Ａ  2015-12-01 00:00:00        日价格涨幅偏离值达7%以上的证券   
5   000002.SZ       万科Ａ  2015-12-02 00:00:00  连续三个交易日内涨幅偏离值累计达20%的证券   
6   000002.SZ       万科Ａ  2015-12-02 00:00:00        日价格涨幅偏离值达7%以上的证券   
7   000002.SZ       万科Ａ  2015-12-09 00:00:00        日价格涨幅偏离值达7%以上的证券   
8   000002.SZ       万科Ａ  2015-12-17 00:00:00        日价格涨幅偏离值达7%以上的证券   
9   000002.SZ       万科Ａ  2015-12-18 00:00:00        日价格涨幅偏离值达7%以上的证券   
10  000002.SZ       万科Ａ  2016-07-04 00:00:00        日价格跌幅偏离值达7%以上的证券   
11  000002.SZ       万科Ａ  2016-07-05 00:00:00        日价格跌幅偏离值达7%以上的证券   
12  000002.SZ       万科Ａ  2016-07-05 00:00:00  连续三个交易日内跌幅偏离值累计达20%的证券   
13  000002.SZ       万科Ａ  2016-08-04 00:00:00        日价格涨幅偏离值达7%以上的证券   
14  000002.SZ       万科Ａ  2016-08-12 00:00:00        日价格涨幅偏离值达7%以上的证券   
15  000002.SZ       万科Ａ  2016-08-15 00:00:00        日价格涨幅偏离值达7%以上的证券   
16  000002.SZ       万科Ａ  2016-08-16 00:00:00  连续三个交易日内涨幅偏离值累计达20%的证券   
17  000002.SZ       万科Ａ  2016-08-16 00:00:00        日价格涨幅偏离值达7%以上的证券   
18  000002.SZ       万科Ａ  2016-08-31 00:00:00        日价格涨幅偏离值达7%以上的证券   
19  000002.SZ       万科Ａ  2016-11-09 00:00:00        日价格涨幅偏离值达7%以上的证券   
20  000002.SZ       万科Ａ  2017-01-13 00:00:00        日价格涨幅偏离值达7%以上的证券   
21  000002.SZ       万科Ａ  2017-06-23 00:00:00        日价格涨幅偏离值达7%以上的证券   
22  000002.SZ       万科Ａ  2017-06-26 00:00:00  连续三个交易日内涨幅偏离值累计达20%的证券   
23  000002.SZ       万科Ａ  2017-06-26 00:00:00        日价格涨幅偏离值达7%以上的证券   
24  000002.SZ       万科Ａ  2017-09-07 00:00:00        日价格涨幅偏离值达7%以上的证券   
25  000002.SZ       万科Ａ  2017-11-21 00:00:00        日价格涨幅偏离值达7%以上的证券   
26  000002.SZ       万科Ａ  2021-02-25 00:00:00           日涨幅偏离值达到7%的证券   
27  000002.SZ       万科Ａ  2022-11-11 00:00:00           日涨幅偏离值达到7%的证券   
28  000002.SZ       万科Ａ  2022-11-29 00:00:00           日涨幅偏离值达到7%的证券   

                 close           SpreadRate      TurnoverVolume  \
0   9.1300000000000008                   10  29708.793799999999   
1   11.130000000000001   9.9800000000000004  2343.0893000000001   
2   9.8499999999999996   8.3599999999999994  23490.928500000002   
3                 13.9   9.9700000000000006  48995.445899999999   
4   16.579999999999998                10.02  37501.637000000002   
5   18.239999999999998                10.01  121600.59819999999   
6   18.239999999999998                10.01  121600.59819999999   
7   19.550000000000001                10.02          35985.1973   
8   22.210000000000001                   10  25833.926500000001   
9                24.43                   10  22389.840199999999   
10  21.989999999999998  -9.9900000000000002              426.63   
11  19.789999999999999                  -10  19905.759999999998   
12  19.789999999999999                  -10  19905.759999999998   
13  19.670000000000002                10.01  37134.658199999998   
14  22.780000000000001                   10  37487.086199999998   
15  25.059999999999999                10.01  32311.062999999998   
16               27.57                10.02  33347.805800000002   
17               27.57                10.02  33347.805800000002   
18               24.93                10.02  23831.257399999999   
19  26.300000000000001   8.5899999999999999  40171.613899999997   
20  21.809999999999999   6.9100000000000001          10642.6641   
21               24.07                10.01  12511.867700000001   
22               26.48                10.01          17111.8298   
23               26.48                10.01          17111.8298   
24  25.969999999999999   9.1199999999999992          12745.6991   
25  31.789999999999999                   10  10817.886200000001   
26  32.990000000000002                   10  25954.038499999999   
27               15.76   9.9800000000000004  29116.540400000002   
28  18.829999999999998   9.9900000000000002  25456.029699999999   
...

```

##### #北向南向资金（沪港通，深港通和港股通）

###### #北向南向资金交易日历

获取交易日列表

```python
from xtquant import xtdata
xtdata.get_trading_dates(market, start_time='', end_time='', count=-1)

```

参数：

| 参数名称 | 类型 | 描述 |
| --- | --- | --- |
| market | string | 市场代码 |
| start_time | string | 起始时间 |
| end_time | string | 结束时间 |
| count | int | 数据个数 |

返回

示例

```python
from xtquant import xtdata

#### 获取沪港通最近十五天交易日历
data1 = xtdata.get_trading_dates(market = "HGT", start_time='', end_time='', count=-1)[-15:]


```

```python
[1695312000000,
 1695571200000,
 1695657600000,
 1695744000000,
 1695830400000,
 1696780800000,
 1696867200000,
 1696953600000,
 1697040000000,
 1697126400000,
 1697385600000,
 1697472000000,
 1697558400000,
 1697644800000,
 1697731200000]

```

###### #获取对应周期的北向南向数据

提示

#### #方式1：内置python

获取对应周期的北向数据

```python
C.get_north_finance_change(period)

```

参数：

| 字段名 | 数据类型 | 描述 |
| --- | --- | --- |
| period | str | 数据周期 |

返回结果：

| 字段名 | 数据类型 | 描述 |
| --- | --- | --- |
| hgtNorthBuyMoney | int | HGT北向买入资金 |
| hgtNorthSellMoney | int | HGT北向卖出资金 |
| hgtSouthBuyMoney | int | HGT南向买入资金 |
| hgtSouthSellMoney | int | HGT南向卖出资金 |
| sgtNorthBuyMoney | int | SGT北向买入资金 |
| sgtNorthSellMoney | int | SGT北向卖出资金 |
| sgtSouthBuyMoney | int | SGT南向买入资金 |
| sgtSouthSellMoney | int | SGT南向卖出资金 |
| hgtNorthNetInFlow | int | HGT北向资金净流入 |
| hgtNorthBalanceByDay | int | HGT北向当日资金余额 |
| hgtSouthNetInFlow | int | HGT南向资金净流入 |
| hgtSouthBalanceByDay | int | HGT南向当日资金余额 |
| sgtNorthNetInFlow | int | SGT北向资金净流入 |
| sgtNorthBalanceByDay | int | SGT北向当日资金余额 |
| sgtSouthNetInFlow | int | SGT南向资金净流入 |
| sgtSouthBalanceByDay | int | SGT南向当日资金余额 |

示例1 通过内置python获取：

```python
#### coding = gbk
def init(C):
    return
#### 获取市场北向数据
def handlebar(C):
    print(C.get_north_finance_change('1d'))

```

```python
{1416153600000: {"hgtNorthBuyMoney": 120820000, "hgtNorthSellMoney": 0,
"hgtSouthBuyMoney": 1772000000, "hgtSouthSellMoney": 84000000,
"sgtNorthBuyMoney": 0, "sgtNorthSellMoney": 0, "sgtSouthBuyMoney": 0,
"sgtSouthSellMoney": 0, "hgtNorthNetInFlow": 13000000000, "hgtNorthBalanceByDay": 0,
"hgtSouthNetInFlow": 1768000000, "hgtSouthBalanceByDay": 8732000000,
"sgtNorthNetInFlow": 0, "sgtNorthBalanceByDay": 0, "sgtSouthNetInFlow": 0, "sgtSouthBalanceByDay": 0}}

```

#### #方式2：原生python

```python
xtdata.get_market_data_ex(
    fields=[], 
    stock_code=[], 
    period='follow', 
    start_time='', 
    end_time='', 
    count=-1, 
    dividend_type='follow', 
    fill_data=True, 
    subscribe=True
    )

```

参数

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| field | list | 取北向数据时填写为[]空列表即可 |
| stock_list | list | 合约代码列表 |
| period | str | 数据周期，可选字段为:"northfinancechange1m"：一分钟周期北向数据"northfinancechange1d"：日线周期北向数据 |
| start_time | str | 数据起始时间，格式为%Y%m%d或%Y%m%d%H%M%S，填""为获取历史最早一天 |
| end_time | str | 数据结束时间，格式为%Y%m%d或%Y%m%d%H%M%S，填""为截止到最新一天 |
| count | int | 数据个数 |
| dividend_type | str | 除权方式,可选值为'none'：不复权'front':前复权'back':后复权'front_ratio': 等比前复权'back_ratio': 等比后复权取此数据时不生效 |
| fill_data | bool | 是否填充数据 |
| subscribe | bool | 订阅数据开关，默认为True，设置为False时不做数据订阅，只读取本地已有数据。 |

返回值

返回一个{stock_code:pd.DataFrame}结构的dict对象，

示例2 通过原生python获取：

```python
#### 该示例演示token获取数据方式
from xtquant import xtdatacenter as xtdc

import xtquant.xtdata as xtdata

xtdc.set_token('这里输入token')
xtdc.init()

s = 'FFFFFF.SGT' # 北向资金代码
period = 'northfinancechange1m' # 数据周期
if 1:
    print('download')
    xtdata.download_history_data(s, period, '20231101', '')
    print('done')

data = xtdata.get_market_data_ex([], [s], period, '', '')[s]
print(data)


```

```python
	time	HGT北向买入资金	HGT北向卖出资金	HGT南向买入资金	HGT南向卖出资金	SGT北向买入资金	SGT北向卖出资金	SGT南向买入资金	SGT南向卖出资金	HGT北向资金净流入	HGT北向当日资金余额	HGT南向资金净流入	HGT南向当日资金余额	SGT北向资金净流入	SGT北向当日资金余额	SGT南向资金净流入	SGT南向当日资金余额
0	1679619600000	0	0	0	0	0	0	0	0	0	52000000000	56482000	41943518000	0	52000000000	38749800	41961250199
1	1679619660000	0	0	0	0	0	0	0	0	0	52000000000	79933000	41920067000	0	52000000000	47571600	41952428400
2	1679619720000	0	0	0	0	0	0	0	0	0	52000000000	104898100	41895101900	0	52000000000	66697000	41933303000
3	1679619780000	0	0	0	0	0	0	0	0	0	52000000000	112106000	41887894000	0	52000000000	80038500	41919961500
4	1679619840000	0	0	0	0	0	0	0	0	0	52000000000	120973900	41879026200	0	52000000000	110223100	41889776900
...	...	...	...	...	...	...	...	...	...	...	...	...	...	...	...	...	...
52802	1699517160000	25931289200	23761060600	7192241300	4497273400	31224095900	33457685500	6649753700	4381821900	3487650300	48512349700	3561839099	38438160900	-956425200	52956425199	2952439099	39047560900
52803	1699517220000	25931289200	23761060600	7192241300	4497273400	31224095900	33457685500	6649753700	4381821900	3487650300	48512349700	3573462800	38426537200	-956425200	52956425199	2953814300	39046185700
52804	1699517280000	25931289200	23761060600	7192241300	4497273400	31224095900	33457685500	6649753700	4381821900	3487650300	48512349700	3550669400	38449330600	-956425200	52956425199	2934226100	39065773900
52805	1699517340000	25931289200	23761060600	7257519800	4531832900	31224095900	33457685500	6717744000	4402893900	3487650300	48512349700	3550669400	38449330600	-956425200	52956425199	2934226100	39065773900
52806	1699517400000	25931289200	23761060600	7257519800	4531832900	31224095900	33457685500	6717744000	4402893900	3487650300	48512349700	3550669400	38449330600	-956425200	52956425199	2934226100	39065773900
52807 rows × 17 columns


```

###### #沪深港通持股数据

提示

获取指定品种的持股明细

```python
C.get_hkt_details(stockcode)

```

参数：

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| stockcode | string | 必须是'stock.market'形式 |

返回结果：

| 参数名称 | 数据类型/单位 | 描述 |
| --- | --- | --- |
| stockCode | str | 股票代码 |
| ownSharesCompany | str | 机构名称 |
| ownSharesAmount | int | 持股数量 |
| ownSharesMarketValue | float | 持股市值 |
| ownSharesRatio | float | 持股数量占比 |
| ownSharesNetBuy | float | 净买入金额（当日持股-前一日持股） |

示例：

```python
#### coding = gbk
def init(C):
    return
def handlebar(C):
    data = C.get_hkt_details('600000.SH')
    print(data)

```

```python
{1696694400053: {"stockCode": "600000.SH", "ownSharesCompany": "香港中央结算有限公司",
"ownSharesAmount": 15, "ownSharesMarketValue": 106.50000000000001,
"ownSharesRatio": 0.0, "ownSharesNetBuy": 0.0}}

```

##### #交易所公告数据

###### #原生Python

提示

获取该数据前需要先调用xtdata.download_history_data进行下载，period参数选择"announcement"

该数据通过get_market_data_ex接口获取，period参数选择"announcement"

该数据是VIP权限数据在新窗口打开

调用方法

```python
get_market_data_ex([],stock_list,period="announcement",start_time = "", end_time = "")

```

参数

| 参数名称 | 类型 | 描述 |
| --- | --- | --- |
| field_list | list | 数据字段列表，传空则为全部字段 |
| stock_list | list | 合约代码列表 |
| period | string | 周期 |
| start_time | string | 起始时间 |
| end_time | string | 结束时间 |
| count | int | 数据个数。默认参数，大于等于0时，若指定了start_time，end_time，此时以end_time为基准向前取count条；若start_time，end_time缺省，默认取本地数据最新的count条数据；若start_time，end_time，count都缺省时，默认取本地全部数据 |

返回值

返回一个 {stock_code:pd.DataFrame} 结构的dict对象，默认的列索引为取得的全部字段. 如果给定了fields参数, 则列索引与给定的fields对应.

示例

```python
from xtquant import xtdata
xtdata.download_history_data('600050.SH','announcement')

data = xtdata.get_market_data_ex([], ['600050.SH'], 'announcement', '', '')

d=data['600050.SH']

print(d.tail())


```

```python
time 证券                                       主题 摘要   格式  \
535  1720195215674               中国联合网络通信股份有限公司第八届董事会第二次会议决议公告     TXT   
536  1720195215850                中国联合网络通信股份有限公司关于聘任公司高级副总裁的公告     TXT   
537  1720713609694     北京市通商律师事务所关于中国联合网络通信股份有限公司差异化分红事宜之法律意见书     TXT   
538  1720713609868             中国联合网络通信股份有限公司2023年年度末期现金红利实施公告     TXT   
539  1721664010707                中国联合网络通信股份有限公司2024年6月份运营数据公告     TXT   

                                                    内容  级别  类型 0-其他 1-财报类  
535  http://static.sse.com.cn/disclosure/listedinfo...   0              0  
536  http://static.sse.com.cn/disclosure/listedinfo...   0              0  
537  http://static.sse.com.cn/disclosure/listedinfo...   0              0  
538  http://static.sse.com.cn/disclosure/listedinfo...   0              0  
539  http://static.sse.com.cn/disclosure/listedinfo...   0              0  

```

##### #获取单季度/年度财务数据

查询股票的市值数据、资产负债数据、现金流数据、利润数据、财务指标数据. 详情通过财务数据列表在新窗口打开查看! 可通过以下api进行查询 :

###### #内置python

获取财务数据前，请先通过界面端数据管理 - 财务数据下载

提示

财务数据接口通过读取下载本地的数据取数，使用前需要补充本地数据。除公告日期和报表截止日期为时间戳毫秒格式其他单位为元或 %，数据主要包括资产负债表(ASHAREBALANCESHEET)、利润表（ASHAREINCOME）、现金流量表（ASHARECASHFLOW）、股本表（CAPITALSTRUCTURE）的主要字段数据以及经过计算的主要财务指标数据（PERSHAREINDEX）。建议使用本文档对照表中的英文表名和迅投英文字段，表名不区分大小写。

#### #ContextInfo.get_financial_data - 获取财务数据

财务数据接口有两种用法，入参和返回值不同，具体如下

##### #用法1，返回目标数据对象

原型

```python
ContextInfo.get_financial_data(fieldList, stockList, startDate, enDate, report_type = 'announce_time')

```

释义

获取财务数据，方法1

参数

| 字段名 | 类型 | 释义与用例 |
| --- | --- | --- |
| fieldList | List（必须） | 财报字段列表：['ASHAREBALANCESHEET.fix_assets', '利润表.净利润'] |
| stockList | List（必须） | 股票列表：['600000.SH', '000001.SZ'] |
| startDate | Str（必须） | 开始时间：'20171209' |
| endDate | Str（必须） | 结束时间：'20171212' |
| report_type | Str（可选） | 报表时间类型，可缺省，默认是按照数据的公告期为区分取数据，设置为 'report_time' 为按照报告期取数据，' announce_time' 为按照公告日期取数据 |

提示

选择按照公告期取数和按照报告期取数的区别：

若某公司当年 4 月 26 日发布上年度年报，如果选择按照公告期取数，则当年 4 月 26 日之后至下个财报发布日期之间的数据都是上年度年报的财务数据。

若选择按照报告期取数，则上年度第 4 季度（上年度 10 月 1 日 - 12 月 31 日）的数据就是上年度报告期的数据。

返回值

函数根据stockList代码列表,startDate,endDate时间范围，返回不同的的数据类型。如下：

| 代码数量 | 时间范围 | 返回类型 |
| --- | --- | --- |
| =1 | =1 | pandas.Series (index = 字段) |
| =1 | >1 | pandas.DataFrame (index = 时间, columns = 字段) |
| >1 | =1 | pandas.DataFrame (index = 代码, columns = 字段) |
| >1 | >1 | pandas.Panel (items = 代码, major_axis = 时间, minor_axis = 字段) |

示例

```python
#### coding:gbk
def init(C):
  pass

def handlebar(C):

  #取总股本和净利润
  fieldList = ['CAPITALSTRUCTURE.total_capital', '利润表.净利润']   
  stockList = ["000001.SZ","000002.SZ","430017.BJ"]
  startDate = '20171209'
  endDate = '20231204'
  data = C.get_financial_data(fieldList, stockList, startDate, endDate, report_type = 'report_time')
  print(data)

```

```python
<class 'pandas.core.panel.Panel'>
Dimensions: 3 (items) x 1453 (major_axis) x 2 (minor_axis)
Items axis: 000001.SZ to 430017.BJ
Major_axis axis: 20171211 to 20231204
Minor_axis axis: total_capital to 净利润

```

##### #用法2，返回目标数据单个值

原型

```python
ContextInfo.get_financial_data(tabname, colname, market, code, report_type = 'report_time', barpos)

```

与用法 1 可同时使用

释义

获取财务数据，方法2

参数

| 字段名 | 类型 | 释义与用例 |
| --- | --- | --- |
| tabname | Str（必须） | 表名：'ASHAREBALANCESHEET' |
| colname | Str（必须） | 字段名：'fix_assets' |
| market | Str（必须） | 市场：'SH' |
| code | Str（必须） | 代码：'600000' |
| report_type | Str（可选） | 报表时间类型，可缺省，默认是按照数据的公告期为区分取数据，设置为 'report_time' 为按照报告期取数据，' announce_time ' 为按照公告日期取数据 |
| barpos | number | 当前 bar 的索引 |

返回值

float：所取字段的数值

示例

```python
#### coding:gbk
def init(C):
  pass
	
def handlebar(C):
  index = C.barpos
  data = C.get_financial_data('ASHAREBALANCESHEET', 'fix_assets', 'SH', '600000', index)
  print(data)

```

```python
42758000000.0

```

#### #ContextInfo.get_raw_financial_data - 获取原始财务数据

提示

取原始财务数据,与get_financial_data相比不填充每个交易日的数据

原型

```python
ContextInfo.get_raw_financial_data(fieldList,stockList,startDate,endDate,report_type='announce_time')


```

释义

取原始财务数据,与get_financial_data相比不填充每个交易日的数据

参数

| 字段名 | 类型 | 释义与用例 |
| --- | --- | --- |
| fieldList | List（必须） | 字段列表：例如 ['资产负债表.固定资产','利润表.净利润'] |
| stockList | List（必须） | 股票列表：例如['600000.SH','000001.SZ'] |
| startDate | Str（必须） | 开始时间：例如 '20171209' |
| endDate | Str（必须） | 结束时间：例如 '20171212' |
| report_type | Str（可选） | 时间类型，可缺省，默认是按照数据的公告期为区分取数据，设置为 'report_time' 为按照报告期取数据，可选值:'announce_time','report_time' |

返回值

函数根据stockList代码列表,startDate,endDate时间范围，返回不同的的数据类型。如下：

| 代码数量 | 时间范围 | 返回类型 |
| --- | --- | --- |
| =1 | =1 | pandas.Series (index = 字段) |
| =1 | >1 | pandas.DataFrame (index = 时间, columns = 字段) |
| >1 | =1 | pandas.DataFrame (index = 代码, columns = 字段) |
| >1 | >1 | pandas.Panel (items = 代码, major_axis = 时间, minor_axis = 字段) |

示例

```python
#encoding:gbk
'''
获取财务数据
'''
import pandas as pd
import numpy as np
import talib

def to_zw(a):
	'''0.中文价格字符串'''
	import numpy as np
	try:
		header = '' if a > 0 else '-'
		if np.isnan(a):
			return '问题数据'
		if abs(a) < 1000:
			return header + str(int(a)) + "元"
		if abs(a) < 10000:
			return header + str(int(a))[0] + "千"
		if abs(a) < 100000000:
			return header + str(int(a))[:-4] + "万" + str(int(a))[-4] + '千'
		else:
			return header + str(int(a))[:-8] + "亿" + str(int(a))[-8:-4] + '万'
	except:
		print(f"问题数据{a}")
		return '问题数据'


def after_init(C):
	fieldList = ['ASHAREINCOME.net_profit_excl_min_int_inc','ASHAREINCOME.revenue'] # 字段表
	stockList = ['000001.SZ'] # 标的
	a=C.get_raw_financial_data(fieldList,stockList,'20150101','20300101',report_type = 'report_time') # 获取原始财务数据
	# print(a)
	for stock in a:
		for key in a[stock]:
			for t in a[stock][key]:
				print(key, timetag_to_datetime(int(t),'%Y%m%d'), to_zw(a[stock][key][t]))
			print('-' *22)
		print('-' *22)


```

```python

ASHAREINCOME.net_profit_excl_min_int_inc 20150331 56亿2900万
ASHAREINCOME.net_profit_excl_min_int_inc 20150630 115亿8500万
ASHAREINCOME.net_profit_excl_min_int_inc 20150930 177亿4000万
ASHAREINCOME.net_profit_excl_min_int_inc 20151231 218亿6500万
ASHAREINCOME.net_profit_excl_min_int_inc 20160331 60亿8600万
ASHAREINCOME.net_profit_excl_min_int_inc 20160630 122亿9200万
ASHAREINCOME.net_profit_excl_min_int_inc 20160930 187亿1900万
ASHAREINCOME.net_profit_excl_min_int_inc 20161231 225亿9900万
ASHAREINCOME.net_profit_excl_min_int_inc 20170331 62亿1400万
ASHAREINCOME.net_profit_excl_min_int_inc 20170630 125亿5400万
ASHAREINCOME.net_profit_excl_min_int_inc 20170930 191亿5300万
ASHAREINCOME.net_profit_excl_min_int_inc 20171231 231亿8900万
ASHAREINCOME.net_profit_excl_min_int_inc 20180331 65亿9500万
ASHAREINCOME.net_profit_excl_min_int_inc 20180630 133亿7200万
ASHAREINCOME.net_profit_excl_min_int_inc 20180930 204亿5600万
ASHAREINCOME.net_profit_excl_min_int_inc 20181231 248亿1800万
ASHAREINCOME.net_profit_excl_min_int_inc 20190331 74亿4600万
ASHAREINCOME.net_profit_excl_min_int_inc 20190630 154亿0300万
ASHAREINCOME.net_profit_excl_min_int_inc 20190930 236亿2100万
ASHAREINCOME.net_profit_excl_min_int_inc 20191231 281亿9500万
ASHAREINCOME.net_profit_excl_min_int_inc 20200331 85亿4800万
ASHAREINCOME.net_profit_excl_min_int_inc 20200630 136亿7800万
ASHAREINCOME.net_profit_excl_min_int_inc 20200930 223亿9800万
ASHAREINCOME.net_profit_excl_min_int_inc 20201231 289亿2800万
ASHAREINCOME.net_profit_excl_min_int_inc 20210331 101亿3200万
ASHAREINCOME.net_profit_excl_min_int_inc 20210630 175亿8300万
ASHAREINCOME.net_profit_excl_min_int_inc 20210930 291亿3500万
ASHAREINCOME.net_profit_excl_min_int_inc 20211231 363亿3600万
ASHAREINCOME.net_profit_excl_min_int_inc 20220331 128亿5000万
ASHAREINCOME.net_profit_excl_min_int_inc 20220630 220亿8800万
ASHAREINCOME.net_profit_excl_min_int_inc 20220930 366亿5900万
ASHAREINCOME.net_profit_excl_min_int_inc 20221231 455亿1600万
ASHAREINCOME.net_profit_excl_min_int_inc 20230331 146亿0200万
ASHAREINCOME.net_profit_excl_min_int_inc 20230630 253亿8700万
ASHAREINCOME.net_profit_excl_min_int_inc 20230930 396亿3500万
----------------------
ASHAREINCOME.revenue 20150331 206亿7100万
ASHAREINCOME.revenue 20150630 465亿7500万
ASHAREINCOME.revenue 20150930 711亿5200万
ASHAREINCOME.revenue 20151231 961亿6300万
ASHAREINCOME.revenue 20160331 275亿3200万
ASHAREINCOME.revenue 20160630 547亿6900万
ASHAREINCOME.revenue 20160930 819亿6800万
ASHAREINCOME.revenue 20161231 1077亿1500万
ASHAREINCOME.revenue 20170331 277亿2600万
ASHAREINCOME.revenue 20170630 540亿6900万
ASHAREINCOME.revenue 20170930 798亿3200万
ASHAREINCOME.revenue 20171231 1057亿8600万
ASHAREINCOME.revenue 20180331 280亿2600万
ASHAREINCOME.revenue 20180630 572亿4100万
ASHAREINCOME.revenue 20180930 866亿6400万
ASHAREINCOME.revenue 20181231 1167亿1600万
ASHAREINCOME.revenue 20190331 324亿7600万
ASHAREINCOME.revenue 20190630 678亿2900万
ASHAREINCOME.revenue 20190930 1029亿5800万
ASHAREINCOME.revenue 20191231 1379亿5800万
ASHAREINCOME.revenue 20200331 379亿2600万
ASHAREINCOME.revenue 20200630 783亿2800万
ASHAREINCOME.revenue 20200930 1165亿6400万
ASHAREINCOME.revenue 20201231 1535亿4200万
ASHAREINCOME.revenue 20210331 417亿8800万
ASHAREINCOME.revenue 20210630 846亿8000万
ASHAREINCOME.revenue 20210930 1271亿9000万
ASHAREINCOME.revenue 20211231 1693亿8300万
ASHAREINCOME.revenue 20220331 462亿0700万
ASHAREINCOME.revenue 20220630 920亿2200万
ASHAREINCOME.revenue 20220930 1382亿6500万
ASHAREINCOME.revenue 20221231 1798亿9500万
ASHAREINCOME.revenue 20230331 450亿9800万
ASHAREINCOME.revenue 20230630 886亿1000万
ASHAREINCOME.revenue 20230930 1276亿3400万
----------------------
----------------------


```

###### #原生python

```python
from xtquant import xtdata
xtdata.get_financial_data(stock_list, table_list=[], start_time='', end_time='', report_type='report_time')

```

提示

选择按照公告期取数和按照报告期取数的区别：

若某公司当年 4 月 26 日发布上年度年报，如果选择按照公告期取数，则当年 4 月 26 日之后至下个财报发布日期之间的数据都是上年度年报的财务数据。

若选择按照报告期取数，则上年度第 4 季度（上年度 10 月 1 日 - 12 月 31 日）的数据就是上年度报告期的数据。

参数

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| stock_list | list | 合约代码列表 |
| table_list | list | 财务数据表名称列表,可选：Balance#资产负债表；Income#利润表；CashFlow#现金流量表 |
| start_time | string | 起始时间 |
| end_time | string | 结束时间 |
| report_type | string | 报表筛选方式,可选：report_time#截止日期；announce_time#披露日期 |

返回

示例

```python
from xtquant import xtdata
#### 取数据前请确保已下载所需要的财务数据
xtdata.download_financial_data(["000001.SZ","600519.SH","430017.BJ"], table_list=["Balance","Income"])
xtdata.get_financial_data(["000001.SZ","600519.SH","430017.BJ"],["Balance","Income"])

```

```python
{'000001.SZ': {'Balance':     m_timetag m_anntime  internal_shoule_recv  fixed_capital_clearance  \
  0    19901231  19910430                   NaN                      NaN   
  1    19911231  19920430                   NaN                      NaN   
  2    19921231  19930226                   NaN                      NaN   
  3    19931231  19940329                   NaN                      NaN   
  4    19940630  19940630                   NaN                -241835.0   
  ..        ...       ...                   ...                      ...   
  101  20220630  20220818                   NaN                      NaN   
  102  20220930  20221025                   NaN                      NaN   
  103  20221231  20230309                   NaN                      NaN   
  104  20230331  20230425                   NaN                      NaN   
  105  20230630  20230824                   NaN                      NaN   
  ...

```

###### #财务数据列表

#### #资产负债表

| 字段名 | 定义 |
| --- | --- |
| m_anntime | 披露日期 |
| m_timetag | 截止日期 |
| internal_shoule_recv | 内部应收款 |
| fixed_capital_clearance | 固定资产清理 |
| should_pay_money | 应付分保账款 |
| settlement_payment | 结算备付金 |
| receivable_premium | 应收保费 |
| accounts_receivable_reinsurance | 应收分保账款 |
| reinsurance_contract_reserve | 应收分保合同准备金 |
| dividends_payable | 应收股利 |
| tax_rebate_for_export | 应收出口退税 |
| subsidies_receivable | 应收补贴款 |
| deposit_receivable | 应收保证金 |
| apportioned_cost | 待摊费用 |
| profit_and_current_assets_with_deal | 待处理流动资产损益 |
| current_assets_one_year | 一年内到期的非流动资产 |
| long_term_receivables | 长期应收款 |
| other_long_term_investments | 其他长期投资 |
| original_value_of_fixed_assets | 固定资产原值 |
| net_value_of_fixed_assets | 固定资产净值 |
| depreciation_reserves_of_fixed_assets | 固定资产减值准备 |
| productive_biological_assets | 生产性生物资产 |
| public_welfare_biological_assets | 公益性生物资产 |
| oil_and_gas_assets | 油气资产 |
| development_expenditure | 开发支出 |
| right_of_split_share_distribution | 股权分置流通权 |
| other_non_mobile_assets | 其他非流动资产 |
| handling_fee_and_commission | 应付手续费及佣金 |
| other_payables | 其他应交款 |
| margin_payable | 应付保证金 |
| internal_accounts_payable | 内部应付款 |
| advance_cost | 预提费用 |
| insurance_contract_reserve | 保险合同准备金 |
| broker_buying_and_selling_securities | 代理买卖证券款 |
| acting_underwriting_securities | 代理承销证券款 |
| international_ticket_settlement | 国际票证结算 |
| domestic_ticket_settlement | 国内票证结算 |
| deferred_income | 递延收益 |
| short_term_bonds_payable | 应付短期债券 |
| long_term_deferred_income | 长期递延收益 |
| undetermined_investment_losses | 未确定的投资损失 |
| quasi_distribution_of_cash_dividends | 拟分配现金股利 |
| provisions_not | 预计负债 |
| cust_bank_dep | 吸收存款及同业存放 |
| provisions | 预计流动负债 |
| less_tsy_stk | 减:库存股 |
| cash_equivalents | 货币资金 |
| loans_to_oth_banks | 拆出资金 |
| tradable_fin_assets | 交易性金融资产 |
| derivative_fin_assets | 衍生金融资产 |
| bill_receivable | 应收票据 |
| account_receivable | 应收账款 |
| advance_payment | 预付款项 |
| int_rcv | 应收利息 |
| other_receivable | 其他应收款 |
| red_monetary_cap_for_sale | 买入返售金融资产款 |
| agency_bus_assets | 以公允价值计量且其变动计入当期损益的金融资产 |
| inventories | 存货 |
| other_current_assets | 其他流动资产 |
| total_current_assets | 流动资产合计 |
| loans_and_adv_granted | 发放贷款及垫款 |
| fin_assets_avail_for_sale | 可供出售金融资产 |
| held_to_mty_invest | 持有至到期投资 |
| long_term_eqy_invest | 长期股权投资 |
| invest_real_estate | 投资性房地产 |
| accumulated_depreciation | 累计折旧 |
| fix_assets | 固定资产 |
| constru_in_process | 在建工程 |
| construction_materials | 工程物资 |
| long_term_liabilities | 长期负债 |
| intang_assets | 无形资产 |
| goodwill | 商誉 |
| long_deferred_expense | 长期待摊费用 |
| deferred_tax_assets | 递延所得税资产 |
| total_non_current_assets | 非流动资产合计 |
| tot_assets | 资产总计 |
| shortterm_loan | 短期借款 |
| borrow_central_bank | 向中央银行借款 |
| loans_oth_banks | 拆入资金 |
| tradable_fin_liab | 交易性金融负债 |
| derivative_fin_liab | 衍生金融负债 |
| notes_payable | 应付票据 |
| accounts_payable | 应付账款 |
| advance_peceipts | 预收账款 |
| fund_sales_fin_assets_rp | 卖出回购金融资产款 |
| empl_ben_payable | 应付职工薪酬 |
| taxes_surcharges_payable | 应交税费 |
| int_payable | 应付利息 |
| dividend_payable | 应付股利 |
| other_payable | 其他应付款 |
| non_current_liability_in_one_year | 一年内到期的非流动负债 |
| other_current_liability | 其他流动负债 |
| total_current_liability | 流动负债合计 |
| long_term_loans | 长期借款 |
| bonds_payable | 应付债券 |
| longterm_account_payable | 长期应付款 |
| grants_received | 专项应付款 |
| deferred_tax_liab | 递延所得税负债 |
| other_non_current_liabilities | 其他非流动负债 |
| non_current_liabilities | 非流动负债合计 |
| tot_liab | 负债合计 |
| cap_stk | 实收资本(或股本) |
| cap_rsrv | 资本公积 |
| specific_reserves | 专项储备 |
| surplus_rsrv | 盈余公积 |
| prov_nom_risks | 一般风险准备 |
| undistributed_profit | 未分配利润 |
| cnvd_diff_foreign_curr_stat | 外币报表折算差额 |
| tot_shrhldr_eqy_excl_min_int | 归属于母公司股东权益合计 |
| minority_int | 少数股东权益 |
| total_equity | 所有者权益合计 |
| tot_liab_shrhldr_eqy | 负债和股东权益总计 |

#### #利润表

| 字段名 | 定义 |
| --- | --- |
| m_anntime | 披露日期 |
| m_timetag | 截止日期 |
| revenue_inc | 营业收入 |
| earned_premium | 已赚保费 |
| real_estate_sales_income | 房地产销售收入 |
| total_operating_cost | 营业总成本 |
| real_estate_sales_cost | 房地产销售成本 |
| research_expenses | 研发费用 |
| surrender_value | 退保金 |
| net_payments | 赔付支出净额 |
| net_withdrawal_ins_con_res | 提取保险合同准备金净额 |
| policy_dividend_expenses | 保单红利支出 |
| reinsurance_cost | 分保费用 |
| change_income_fair_value | 公允价值变动收益 |
| futures_loss | 期货损益 |
| trust_income | 托管收益 |
| subsidize_revenue | 补贴收入 |
| other_business_profits | 其他业务利润 |
| net_profit_excl_merged_int_inc | 被合并方在合并前实现净利润 |
| int_inc | 利息收入 |
| handling_chrg_comm_inc | 手续费及佣金收入 |
| less_handling_chrg_comm_exp | 手续费及佣金支出 |
| other_bus_cost | 其他业务成本 |
| plus_net_gain_fx_trans | 汇兑收益 |
| il_net_loss_disp_noncur_asset | 非流动资产处置收益 |
| inc_tax | 所得税费用 |
| unconfirmed_invest_loss | 未确认投资损失 |
| net_profit_excl_min_int_inc | 归属于母公司所有者的净利润 |
| less_int_exp | 利息支出 |
| other_bus_inc | 其他业务收入 |
| revenue | 营业总收入 |
| total_expense | 营业成本 |
| less_taxes_surcharges_ops | 营业税金及附加 |
| sale_expense | 销售费用 |
| less_gerl_admin_exp | 管理费用 |
| financial_expense | 财务费用 |
| less_impair_loss_assets | 资产减值损失 |
| plus_net_invest_inc | 投资收益 |
| incl_inc_invest_assoc_jv_entp | 联营企业和合营企业的投资收益 |
| oper_profit | 营业利润 |
| plus_non_oper_rev | 营业外收入 |
| less_non_oper_exp | 营业外支出 |
| tot_profit | 利润总额 |
| net_profit_incl_min_int_inc | 净利润 |
| net_profit_incl_min_int_inc_after | 净利润(扣除非经常性损益后) |
| minority_int_inc | 少数股东损益 |
| s_fa_eps_basic | 基本每股收益 |
| s_fa_eps_diluted | 稀释每股收益 |
| total_income | 综合收益总额 |
| total_income_minority | 归属于少数股东的综合收益总额 |
| other_compreh_inc | 其他收益 |

#### #现金流表

| 字段名 | 定义 |
| --- | --- |
| m_anntime | 披露日期 |
| m_timetag | 截止日期 |
| cash_received_ori_ins_contract_pre | 收到原保险合同保费取得的现金 |
| net_cash_received_rei_ope | 收到再保险业务现金净额 |
| net_increase_insured_funds | 保户储金及投资款净增加额 |
| net_increase_in_disposal | 处置交易性金融资产净增加额 |
| cash_for_interest | 收取利息、手续费及佣金的现金 |
| net_increase_in_repurchase_funds | 回购业务资金净增加额 |
| cash_for_payment_original_insurance | 支付原保险合同赔付款项的现金 |
| cash_payment_policy_dividends | 支付保单红利的现金 |
| disposal_other_business_units | 处置子公司及其他收到的现金 |
| cash_received_from_pledges | 减少质押和定期存款所收到的现金 |
| cash_paid_for_investments | 投资所支付的现金 |
| net_increase_in_pledged_loans | 质押贷款净增加额 |
| cash_paid_by_subsidiaries | 取得子公司及其他营业单位支付的现金净额 |
| increase_in_cash_paid | 增加质押和定期存款所支付的现金 |
| cass_received_sub_abs | 其中子公司吸收现金 |
| cass_received_sub_investments | 其中:子公司支付给少数股东的股利、利润 |
| minority_shareholder_profit_loss | 少数股东损益 |
| unrecognized_investment_losses | 未确认的投资损失 |
| ncrease_deferred_income | 递延收益增加(减:减少) |
| projected_liability | 预计负债 |
| increase_operational_payables | 经营性应付项目的增加 |
| reduction_outstanding_amounts_less | 已完工尚未结算款的减少(减:增加) |
| reduction_outstanding_amounts_more | 已结算尚未完工款的增加(减:减少) |
| goods_sale_and_service_render_cash | 销售商品、提供劳务收到的现金 |
| net_incr_dep_cob | 客户存款和同业存放款项净增加额 |
| net_incr_loans_central_bank | 向中央银行借款净增加额(万元) |
| net_incr_fund_borr_ofi | 向其他金融机构拆入资金净增加额 |
| net_incr_fund_borr_ofi | 拆入资金净增加额 |
| tax_levy_refund | 收到的税费与返还 |
| cash_paid_invest | 投资支付的现金 |
| other_cash_recp_ral_oper_act | 收到的其他与经营活动有关的现金 |
| stot_cash_inflows_oper_act | 经营活动现金流入小计 |
| goods_and_services_cash_paid | 购买商品、接受劳务支付的现金 |
| net_incr_clients_loan_adv | 客户贷款及垫款净增加额 |
| net_incr_dep_cbob | 存放中央银行和同业款项净增加额 |
| handling_chrg_paid | 支付利息、手续费及佣金的现金 |
| cash_pay_beh_empl | 支付给职工以及为职工支付的现金 |
| pay_all_typ_tax | 支付的各项税费 |
| other_cash_pay_ral_oper_act | 支付其他与经营活动有关的现金 |
| stot_cash_outflows_oper_act | 经营活动现金流出小计 |
| net_cash_flows_oper_act | 经营活动产生的现金流量净额 |
| cash_recp_disp_withdrwl_invest | 收回投资所收到的现金 |
| cash_recp_return_invest | 取得投资收益所收到的现金 |
| net_cash_recp_disp_fiolta | 处置固定资产、无形资产和其他长期投资收到的现金 |
| other_cash_recp_ral_inv_act | 收到的其他与投资活动有关的现金 |
| stot_cash_inflows_inv_act | 投资活动现金流入小计 |
| cash_pay_acq_const_fiolta | 购建固定资产、无形资产和其他长期投资支付的现金 |
| other_cash_pay_ral_oper_act | 支付其他与投资的现金 |
| stot_cash_outflows_inv_act | 投资活动现金流出小计 |
| net_cash_flows_inv_act | 投资活动产生的现金流量净额 |
| cash_recp_cap_contrib | 吸收投资收到的现金 |
| cash_recp_borrow | 取得借款收到的现金 |
| proc_issue_bonds | 发行债券收到的现金 |
| other_cash_recp_ral_fnc_act | 收到其他与筹资活动有关的现金 |
| stot_cash_inflows_fnc_act | 筹资活动现金流入小计 |
| cash_prepay_amt_borr | 偿还债务支付现金 |
| cash_pay_dist_dpcp_int_exp | 分配股利、利润或偿付利息支付的现金 |
| other_cash_pay_ral_fnc_act | 支付其他与筹资的现金 |
| stot_cash_outflows_fnc_act | 筹资活动现金流出小计 |
| net_cash_flows_fnc_act | 筹资活动产生的现金流量净额 |
| eff_fx_flu_cash | 汇率变动对现金的影响 |
| net_incr_cash_cash_equ | 现金及现金等价物净增加额 |
| cash_cash_equ_beg_period | 期初现金及现金等价物余额 |
| cash_cash_equ_end_period | 期末现金及现金等价物余额 |
| net_profit | 净利润 |
| plus_prov_depr_assets | 资产减值准备 |
| depr_fa_coga_dpba | 固定资产折旧、油气资产折耗、生产性物资折旧 |
| amort_intang_assets | 无形资产摊销 |
| amort_lt_deferred_exp | 长期待摊费用摊销 |
| decr_deferred_exp | 待摊费用的减少 |
| incr_acc_exp | 预提费用的增加 |
| loss_disp_fiolta | 处置固定资产、无形资产和其他长期资产的损失 |
| loss_scr_fa | 固定资产报废损失 |
| loss_fv_chg | 公允价值变动损失 |
| fin_exp | 财务费用 |
| invest_loss | 投资损失 |
| decr_deferred_inc_tax_assets | 递延所得税资产减少 |
| incr_deferred_inc_tax_liab | 递延所得税负债增加 |
| decr_inventories | 存货的减少 |
| decr_oper_payable | 经营性应收项目的减少 |
| others | 其他 |
| im_net_cash_flows_oper_act | 经营活动产生现金流量净额 |
| conv_debt_into_cap | 债务转为资本 |
| conv_corp_bonds_due_within_1y | 一年内到期的可转换公司债券 |
| fa_fnc_leases | 融资租入固定资产 |
| end_bal_cash | 现金的期末余额 |
| less_beg_bal_cash | 现金的期初余额 |
| plus_end_bal_cash_equ | 现金等价物的期末余额 |
| less_beg_bal_cash_equ | 现金等价物的期初余额 |
| im_net_incr_cash_cash_equ | 现金及现金等价物的净增加额 |
| tax_levy_refund | 收到的税费返还 |

#### #股本表

| 中文字段 | 迅投字段 |
| --- | --- |
| 总股本 | total_capital |
| 已上市流通A股 | circulating_capital |
| 限售流通股份 | restrict_circulating_capital |
| 变动日期 | m_timetag |
| 公告日 | m_anntime |

#### #主要指标

| 中文字段 | 迅投字段 |
| --- | --- |
| 每股经营活动现金流量 | s_fa_ocfps |
| 每股净资产 | s_fa_bps |
| 基本每股收益 | s_fa_eps_basic |
| 稀释每股收益 | s_fa_eps_diluted |
| 每股未分配利润 | s_fa_undistributedps |
| 每股资本公积金 | s_fa_surpluscapitalps |
| 扣非每股收益 | adjusted_earnings_per_share |
| 净资产收益率 | du_return_on_equity |
| 销售毛利率 | sales_gross_profit |
| 主营收入同比增长 | inc_revenue_rate |
| 净利润同比增长 | du_profit_rate |
| 归属于母公司所有者的净利润同比增长 | inc_net_profit_rate |
| 扣非净利润同比增长 | adjusted_net_profit_rate |
| 营业总收入滚动环比增长 | inc_total_revenue_annual |
| 归属净利润滚动环比增长 | inc_net_profit_to_shareholders_annual |
| 扣非净利润滚动环比增长 | adjusted_profit_to_profit_annual |
| 加权净资产收益率 | equity_roe |
| 摊薄净资产收益率 | net_roe |
| 摊薄总资产收益率 | total_roe |
| 毛利率 | gross_profit |
| 净利率 | net_profit |
| 实际税率 | actual_tax_rate |
| 预收款营业收入 | pre_pay_operate_income |
| 销售现金流营业收入 | sales_cash_flow |
| 资产负债比率 | gear_ratio |
| 存货周转率 | inventory_turnover |

#### #十大股东/十大流通股东

| 中文字段 | 迅投字段 |
| --- | --- |
| 公告日期 | declareDate |
| 截止日期 | endDate |
| 股东名称 | name |
| 股东类型 | type |
| 持股数量 | quantity |
| 变动原因 | reason |
| 持股比例 | ratio |
| 股份性质 | nature |
| 持股排名 | rank |

#### #股东数

| 中文字段 | 迅投字段 |
| --- | --- |
| 公告日期 | declareDate |
| 截止日期 | endDate |
| 股东总数 | shareholder |
| A股东户数 | shareholderA |
| B股东户数 | shareholderB |
| H股东户数 | shareholderH |
| 已流通股东户数 | shareholderFloat |
| 未流通股东户数 | shareholderOther |



---

### #数据浏览器使用教程

**来源**: [https://dict.thinktrader.net/dictionary/data_browser_barra_factor.html](https://dict.thinktrader.net/dictionary/data_browser_barra_factor.html)



#### #数据浏览器使用教程

数据浏览器包含清洗过的财务数据、BARRA 因子等高质量数据。

本教程以 BARRA 因子为例，介绍从下载到使用的流程。

##### #纵览

当开通数据浏览器权限后，可在行情-数据页面，刷新数据浏览器列表，找到对应你需要的高级数据。

###### #代码下载

#### #示例

```python
from xtquant import xtdata

#### 第一步：下载数据浏览器全部表信息（metatable）
xtdata.download_metatable_data()
#### 第二步：获取表名
metainfo = xtdata.get_metatable_list()
print(metainfo)

```

#### #参数说明

无参数

#### #返回结果

表对应的中文名，与界面对应

```python
{'cne1d_100_asset_data': '残差风险表', 'cne1d_100_asset_dlyspecret': '资产残差收益表', 'cne1d_100_asset_exposure_wide': '资产对每个因子的暴露度（宽表）', 'cne1d_100_covariance': '因子协方差矩阵', 'cne1d_100_dlyfacret_wide': '因子日度收益', 'cne1_daily_asset_price': '每日资产收益、收盘价和流通市值', 'cne1_rates': '汇率和无风险收益率'}


```

##### #下载

###### #界面下载

鼠标移动到对应的数据，可以触发下载按钮，点击进入下载页面，整体下载数据

###### #代码下载

你也可以使用如下 Python 代码，将指定的高级数据下载到本地。

#### #

```python
#### 第二步：下载 
k = 'cne1d_100_asset_exposure_wide' # cne1d_100_asset_exposure_wide
#### 参数说明对照优化如下
xtdata.download_tabular_data(
    stock_list=['XXXXXX.XX'],     # 股票代码列表
    period=k,                   # 表名（如BARRA因子表）
    start_time='20151001',       # 起始日期（YYYYMMDD）
    end_time='20300101',         # 截止日期（YYYYMMDD）
    incrementally=None,          # 是否增量下载，默认None
    download_type='validatebypage'   # 下载类型，通常为'validatebypage'
)


```

#### #参数说明

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| stock_list | list | 证券代码列表，固定为['XXXXXX.XX']，无需修改 |
| period | str | 数据表名称（如BARRA因子表） |
| start_time | str | 开始日期，格式YYYYMMDD |
| end_time | str | 结束日期，格式YYYYMMDD |
| incrementally | bool/None | 是否增量下载 |
| download_type | str | 下载类型，包含'bypage',按条数下载。'byregion'按时间范围下载。'validationbypage'数据校验按条数下载（注意参数拼写） |
| source | str | 指定下载地址 |

#### #返回结构

下载无返回

##### #使用

###### #界面使用

鼠标移动到对应数据，可以触发应用按钮，点击应用，数据以因子指标形式展示到对应品种主图下方。

在指标上点击右键-编辑指标，可以进入因子公式编辑页面， 查看因子公式写法。

###### #代码调用

你也可以使用如下 Python 代码，调用指定的数据：

#### #示例

```python
from xtquant import xtdata
k = 'cne1d_100_asset_exposure_wide' # 
df = xtdata.get_tabular_data([k], ['XXXXXX.XX'], period='', start_time='20251201', end_time='', count=-1)

print(df.head())
print(df.columns)

```

#### #参数说明

| 参数 | 类型 | 说明 |
| --- | --- | --- |
| field_list | list | 数据表名列表，从get_metatable_list获取，如cne1d_100_asset_exposure_wide |
| stock_list | list | 数据库列表，固定为['XXXXXX.XX'] |
| period | str | 时间区间类型，默认为空字符串'' |
| start_time | str | 起始日期，格式为'YYYYMMDD' |
| end_time | str | 结束日期，格式为'YYYYMMDD'，可留空 |
| count | int | 返回记录数量，-1 表示返回全部数据 |
| dividend_type | str | 除权类型，默认'none'，除非有特殊需求无需修改 |
| fill_data | bool | 是否补齐空缺数据，默认为True，通常无需修改 |

#### #返回结构

DataFrame 宽表结构，这里建议执行下一步宽表转换为长表，对应数据字典查看。

```python
   cne1d_100_asset_exposure_wide.trade_date  ...  cne1d_100_asset_exposure_wide.instrument_id
0                                  20251201  ...                                    000001.SZ
1                                  20251201  ...                                    000002.SZ
2                                  20251201  ...                                    000004.SZ
3                                  20251201  ...                                    000006.SZ
4                                  20251201  ...                                    000007.

```

##### #表名和对应关系处理

###### #宽表转换为长表

代码示例如下：

```python
#### 1. 预处理：去掉不需要转换的非因子列（如果有 id, seq, timetag 等无关列，建议先剔除）
#### 根据你提供的列表，这些列似乎不是因子，不需要 melt 进去：
ignore_cols = [
    'cne1d_100_asset_exposure_wide.id', 
    'cne1d_100_asset_exposure_wide.seq', 
    'cne1d_100_asset_exposure_wide.timetag'
]
#### 如果 df 里有这些列，先 drop 掉，防止它们被当成因子
df_clean = df.drop(columns=[c for c in ignore_cols if c in df.columns])

#### 2. 重命名“锚点列”（即保持不变的主键列）
#### 将宽表里的 id 和 date 映射回长表要求的名字
df_clean = df_clean.rename(columns={
    'cne1d_100_asset_exposure_wide.instrument_id': 'sid',
    'cne1d_100_asset_exposure_wide.trade_date': 'DataDate'
})

#### 3. 使用 melt 进行“逆透视”
#### id_vars: 不需要动的列（主键）
#### var_name: 原来的列名变成新的一列，这一列叫什么？ -> 叫 'Factor'
#### value_name: 原来的单元格数值变成新的一列，这一列叫什么？ -> 叫 'Exposure'
df_long = df_clean.melt(
    id_vars=['sid', 'DataDate'], 
    var_name='Factor', 
    value_name='Exposure'
)

#### 4. 清洗 Factor 列的内容
#### 此时 Factor 列里还是 "cne1d_100_asset_exposure_wide.size" 这种长名字
#### 我们需要把前缀去掉，只保留 "size", "beta" 等
prefix = 'cne1d_100_asset_exposure_wide.'
df_long['Factor'] = df_long['Factor'].str.replace(prefix, '', regex=False)

#### 5. (可选) 大写转换
#### 图片里的因子名是 'MARKET', 'SIZE' (全大写)，而宽表列名通常是小写
df_long['Factor'] = df_long['Factor'].str.upper()

#### 6. 调整列顺序以完全匹配图片
df_final = df_long[['sid', 'Factor', 'Exposure', 'DataDate']]

#### 查看结果
print(df_final.head())


```

###### #返回结构

DataFrame 长表结构

```python
--- 2. 最终长表 (df_final) ---
          sid   Factor  Exposure  DataDate
0   000001.SZ     BANK      1.00  20231229
1   000001.SZ     BETA      1.20  20231229
2   000001.SZ  FOODBEV      0.00  20231229
3   000001.SZ   MARKET      1.00  20231229
4   000001.SZ     SIZE     -0.56  20231229
5   000002.SZ     BANK      0.00  20231229
6   000002.SZ     BETA      0.90  20231229
...


```

###### #对应字典查询

(4) CNE1D_100_Asset_Exposure

| 字段 | 格式 | 释义 | 样例 |
| --- | --- | --- | --- |
| sid | varchar | 股票代码 | 000001.SZ |
| Factor | varchar | 因子 | MARKET |
| Exposure | int | 股票对因子暴露度 | 1 |
| DataDate | int | 日期 | 20231229 |

##### #完整数据字典

###### #CNEXTRD 模型解读

| 模型 | 数据名称 | 描述 | 数据名称 (英文) |
| --- | --- | --- | --- |
| CNEXTRD | 因子协方差矩阵 | 各风险因子之间协方差关系的矩阵，对角线元素为单个因子的方差，非对角线元素为因子间的协方差。用于衡量因子波动的相关性，是计算前瞻性风险和优化投资组合的核心数据。 | Covariance |
|  | 无风险收益率 | 无风险收益率为 SHIBOR（3 个月）的年化收益率 | Rates |
|  | 因子日度收益 | 各风险因子在交易日内的收益率，计算方式为股票收益率对各个因子暴露度回归得到。该表为全量历史表。 | DlyFacRet |
|  | 每日股票收益、收盘价和流通市值 | 个股总收益率，未复权的收盘价，个股总收益用于计算横截面的回归过程。 | Daily_Asset_Price |
|  | 个股残差风险 | 因子模型中无法被系统性因子解释的部分风险，又称非系统性风险或特有风险，用回归残差的标准差衡量。 | Asset_Data |
|  | 个股对每个因子的暴露度 | 全部 A 股（含北交所）的市场、行业、风格因子暴露度。风格因子暴露度为偏离全市场平均水平的标准差，行业因子暴露度为虚拟变量，所有股票在市场因子上暴露度为 1。 | Asset_Exposure |

提供的表格列表如下：

###### #数据文件列表汇总

| 文件名 | 释义 |
| --- | --- |
| CNE1D_100_Asset_DlySpecRet | 资产残差收益 |
| CNE1_Daily_Asset_Price | 每日资产收益、收盘价和流通市值 |
| CNE1_Rates | 汇率和无风险收益率 |
| CNE1D_100_Asset_Exposure | 资产对每个因子的暴露度 |
| CNE1D_100_DlyFacRet | 因子日度收益 |
| CNE1D_100_Covariance | 因子协方差矩阵 |
| CNE1D_100_Asset_Data | 残差风险 |
| CNE1D_100_ETF_Exposure | ETF 组合对每个因子的暴露度 |
| CNE1D_100_Factors | 因子中英文名称映射表 |

###### #(1) CNE1D_100_Asset_DlySpecRet

| 字段 | 格式 | 释义 | 样例 |
| --- | --- | --- | --- |
| sid | varchar | 股票代码 | 000001.SZ |
| SpecificReturn | numeric | 残差收益 | -0.431576664 |
| DataDate | int | 日期 | 20231229 |

###### #(2) CNE1D_Daily_Asset_Price

| 字段 | 格式 | 释义 | 样例 |
| --- | --- | --- | --- |
| sid | varchar | 股票代码 | 603088.SH |
| Price | numeric | 收盘价 | 8.62 |
| Capt | numeric | 流通市值 | 373516.9576 |
| PriceSource | varchar | 数据源 | CSC |
| Currency | varchar | 币种 | CNY |
| DlyReturn% | numeric | 日收益率 (单位：%) | 0.466246605 |
| DataDate | int | 日期 | 20231229 |

###### #(3) CNE1_Rates

| 字段 | 格式 | 释义 | 样例 |
| --- | --- | --- | --- |
| !Currency | varchar | 币种 | CNY |
| USDxrate | numeric | 美元汇率 | 6.5 |
| RFRate% | numeric | 无风险收益率 基于 6 个月 shibor 收益率计算 (单位：%) | 2.53 |
| DataDate | int | 日期 | 20231229 |

###### #(4) CNE1D_100_Asset_Exposure

| 字段 | 格式 | 释义 | 样例 |
| --- | --- | --- | --- |
| sid | varchar | 股票代码 | 000001.SZ |
| Factor | varchar | 因子 | MARKET |
| Exposure | int | 股票对因子暴露度 | 1 |
| DataDate | int | 日期 | 20231229 |

###### #(5) CNE1D_100_DlyFacRet

| 字段 | 格式 | 释义 | 样例 |
| --- | --- | --- | --- |
| !Factor | varchar | 因子 | MARKET |
| DlyReturn | numeric | 日收益率 | 0.016697795 |
| DataDate | int | 日期 | 20060105 |

###### #(6) CNE1D_100_Covariance

| 字段 | 格式 | 释义 | 样例 |
| --- | --- | --- | --- |
| !Factor1 | varchar | 因子 1 | AIRLINE |
| Factor2 | varchar | 因子 2 | AGRICULTURE |
| VarCovar | numeric | 协方差 | 26.53 |
| DataDate | int | 日期 | 20220104 |

###### #(7) CNE1D_100_Asset_Data

| 字段 | 格式 | 释义 | 样例 |
| --- | --- | --- | --- |
| sid | varchar | 股票代码 | 000001.SZ |
| SpecRisk% | numeric | 残差风险 (单位：%) | 11.09479345 |
| DataDate | int | 日期 | 20231229 |

###### #(8) CNE1D_100_ETF_Exposure

| 字段 | 格式 | 释义 | 样例 |
| --- | --- | --- | --- |
| sid | varchar | ETF 代码 | 159150.SZ |
| DataDate | int | 日期 | 20231229 |
| Factor | varchar | 因子 | AGRICULTURE |
| Exposure | numeric | ETF 对因子暴露度 | 0.059283241 |

注：以上文件的 return 数值中，若单位标注为%，则以此为单位；否则以绝对数值为单位。

###### #CNE1D_100_Factors（因子中英文名称映射表）

| Factor | name | FactorGroup | Chinese_name | Factor_Group_Chinese |
| --- | --- | --- | --- | --- |
| AGR | Agriculture | 2-Industries | 农林牧渔 | 行业 |
| BASCHEM | Chemical | 2-Industries | 基础化工 | 行业 |
| STEEL | Steel | 2-Industries | 钢铁 | 行业 |
| METAL | Nonferrous Metals | 2-Industries | 有色金属 | 行业 |
| ELECTRN | Electronic Engineering | 2-Industries | 电子 | 行业 |
| AUTO | Automobile | 2-Industries | 汽车 | 行业 |
| HOMEAPP | Home Appliances | 2-Industries | 家用电器 | 行业 |
| FOODBEV | Food And Beverage | 2-Industries | 食品饮料 | 行业 |
| TEXTLAPP | Textiles & Apparel | 2-Industries | 纺织服饰 | 行业 |
| LIGHTIND | Light Manufacturing | 2-Industries | 轻工制造 | 行业 |
| PHARMBIO | Pharmaceutical Distribution | 2-Industries | 制药 | 行业 |
| BEAUTYCARE | Health Care | 2-Industries | 医疗器械 | 行业 |
| UTILITY | Public Utility | 2-Industries | 公用事业 | 行业 |
| TRANSPRT | Transportation | 2-Industries | 地面交通 | 行业 |
| REALEST | Real Estate | 2-Industries | 房地产 | 行业 |
| COMMERET | Commercial Trade | 2-Industries | 商贸零售 | 行业 |
| SOCIASER | Social Services | 2-Industries | 社会服务 | 行业 |
| BANK | Bank | 2-Industries | 银行 | 行业 |
| FINAN | Non-banking financials | 2-Industries | 非银 | 行业 |
| CONG | Conglomerates | 2-Industries | 综合 | 行业 |
| BUILDMAT | Building materials | 2-Industries | 建筑材料 | 行业 |
| CONSTDEC | Construction & Decoration | 2-Industries | 建筑装饰 | 行业 |
| ELECEQP | Electrical Equipment | 2-Industries | 电力设备 | 行业 |
| CAPEQ | Capital Equipment | 2-Industries | 机械设备 | 行业 |
| DEFENCE | Defence | 2-Industries | 国防军工 | 行业 |
| COMPUTER | Computer | 2-Industries | 计算机 | 行业 |
| MEDIA | Media | 2-Industries | 传媒 | 行业 |
| COMM | Communications | 2-Industries | 通信 | 行业 |
| COAL | Coal | 2-Industries | 煤炭 | 行业 |
| PETRO | Petroleum and Petrochemical | 2-Industries | 石油石化 | 行业 |
| ENVIRPRO | Environmental Protection | 2-Industries | 环保 | 行业 |
| NE | State-owned Enterprise | 1-Risk Indices | 央国企 | 风格 |
| ANLYSTSN | Analyst Sentiment | 1-Risk Indices | 分析师情绪 | 风格 |
| BETA | Beta | 1-Risk Indices | 贝塔 | 风格 |
| CROWD | Crowd | 1-Risk Indices | 个股拥挤度 | 风格 |
| DIVYILD | Dividend Yield | 1-Risk Indices | 股息率 | 风格 |
| EARNQLTY | Earning Quality | 1-Risk Indices | 盈利质量 | 风格 |
| EARNVAR | Earnings Varibility | 1-Risk Indices | 盈利波动率 | 风格 |
| GROWTH | Growth | 1-Risk Indices | 成长 | 风格 |
| INDMOM | Industry Momentum | 1-Risk Indices | 行业动量 | 风格 |
| INVSQLTY | Investment Quality | 1-Risk Indices | 投资质量 | 风格 |
| LEVERAGE | Leverage | 1-Risk Indices | 杠杆 | 风格 |
| LIQUIDITY | Liquidity | 1-Risk Indices | 流动性 | 风格 |
| LTREVRSL | Long-Term Reversal | 1-Risk Indices | 长期反转 | 风格 |
| MIDCAP | Midcap | 1-Risk Indices | 中盘股 | 风格 |
| MLFAC | Machine Learning | 1-Risk Indices | 机器学习 | 风格 |
| MOMENTUM | Momentum | 1-Risk Indices | 动量 | 风格 |
| Other | Private Enterprise | 1-Risk Indices | 民营企业 | 风格 |
| PROFIT | Profitability | 1-Risk Indices | 盈利能力 | 风格 |
| RESVOL | Residual Volatility | 1-Risk Indices | 残差波动率 | 风格 |
| SEASONALITY | Seasonality | 1-Risk Indices | 股价季节性 | 风格 |
| SIZE | Size | 1-Risk Indices | 大小盘 | 风格 |
| STREVRSL | Short-Term Reversal | 1-Risk Indices | 短期反转 | 风格 |
| VALUE | Value | 1-Risk Indices | 价值 | 风格 |
| MARKET | Market | 5-Market | 市场因子 | 市场 |



---

### #获取行业概念数据

**来源**: [https://dict.thinktrader.net/dictionary/industry.html](https://dict.thinktrader.net/dictionary/industry.html)



##### #获取行业概念数据

提示

获取行业/板块信息前，需要先通过download_sector_data下载板块分类信息，或者在界面端下载中心手动选择全部板块

提供行业板块信息，概念板块信息，包含行业代码、名称等。

###### #下载板块分类信息

调用方法

```python
from xtquant import xtdata
xtdata.download_sector_data()

```

参数

返回值

示例

```python
from xtquant import xtdata
xtdata.download_sector_data()

```

###### #下载历史板块分类信息

调用方法

```python
from xtquant import xtdata
xtdata.download_history_contracts()

```

参数

返回值

示例

```python
from xtquant import xtdatacenter as xtdc  

xtdc.set_token("这里输入token")

xtdc.init()

from xtquant import xtdata

xtdata.download_history_contracts()


```

###### #获取板块分类信息数据

调用方法

```python
from xtquant import xtdata
xtdata.get_sector_list()

```

参数

返回值

示例

```python
from xtquant import xtdata
sector_list = xtdata.get_sector_list()

```

```python
[ '1000SW1交通运输',
 '1000SW1传媒',
 '1000SW1公用事业',
 '1000SW1农林牧渔',
 '1000SW1医药生物',
 '1000SW1商贸零售',
 '1000SW1国防军工',
 '1000SW1基础化工',
 '1000SW1家用电器',
 '1000SW1建筑材料',
 '1000SW1建筑装饰',
 '1000SW1房地产',
 '1000SW1有色金属',
 '1000SW1机械设备',...]

```

###### #获取板块成分股数据

调用方法

```python
from xtquant import xtdata
xtdata.get_stock_list_in_sector(sector_name)

```

参数

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| sector_name | string | 板块名，如'沪深300'，'中证500'、'上证50'、'我的自选'等 |

返回值

示例1:获取当最新板块数据

```python
#### 获取沪深300的板块成分股
from xtquant import xtdata
sector = xtdata.get_stock_list_in_sector('沪深300')
print(sector)


```

```python
['000001.SZ', '000002.SZ', '000063.SZ', '000069.SZ',...]

```

示例2:获取板块退市股票数据

```python
from xtquant import xtdatacenter as xtdc  

xtdc.set_token("这里输入token")

xtdc.init()


from xtquant import xtdata

xtdata.download_history_contracts()

print([i for i in xtdata.get_sector_list() if "过期" in i])

print("="*10)

print(xtdata.get_stock_list_in_sector('过期上证A股'))

```

```python
['过期上期所', '过期上证A股', '过期上证B股', '过期上证期权', '过期上证转债', '过期中金所', '过期大商所', '过期沪深A股', '过期沪深B股', '过期沪深转债', '过期深证A股', '过期深证B股', '过期深证期权', '过期深证转债', '过期科创板', '过期能源中心', '过期郑商所']
==========
['600001.SH', '600003.SH', '600005.SH', '600068.SH', '600069.SH', '600074.SH', '600077.SH', '600086.SH', '600087.SH', '600090.SH', '600091.SH', '600093.SH', '600102.SH', '600122.SH', '600139.SH', '600145.SH', '600146.SH', '600175.SH', '600209.SH', '600240.SH', '600242.SH', '600247.SH', '600253.SH', '600260.SH', '600263.SH', '600270.SH', '600275.SH', '600291.SH', '600311.SH', '600317.SH', '600357.SH', '600385.SH', '600393.SH', '600401.SH', '600432.SH', '600466.SH', '600485.SH', '600532.SH', '600553.SH', '600555.SH', '600591.SH', '600607.SH', '600614.SH', '600631.SH', '600634.SH', '600652.SH', '600656.SH', '600677.SH', '600680.SH', '600687.SH', '600695.SH', '600701.SH', '600723.SH', '600747.SH', '600767.SH', '600781.SH', '600806.SH', '600832.SH', '600842.SH', '600849.SH', '600856.SH', '600870.SH', '600890.SH', '600891.SH', '600896.SH', '600978.SH', '600991.SH', '601258.SH', '601268.SH', '601299.SH', '601313.SH', '601558.SH', '603157.SH', '603996.SH', '688086.SH', '688555.SH']

```

###### #获取概念成分股数据

调用方法

```python
from xtquant import xtdata
xtdata.get_stock_list_in_sector(sector_name)

```

参数

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| sector_name | string | 板块名，如'GN上海'等 |

返回值

示例

```python
#### 获取GN上海的板块成分股
from xtquant import xtdata
sector = xtdata.get_stock_list_in_sector('GN上海')
print(sector)

```

```python
['000863.SZ', '001266.SZ', '002022.SZ', '002269.SZ',...]

```

###### #获取迅投行业成分股数据

调用方法

```python
from xtquant import xtdata
xtdata.get_stock_list_in_sector(sector_name)

```

参数

| 参数名称 | 数据类型 | 描述 |
| --- | --- | --- |
| sector_name | string | 板块名，如'SW1汽车'等 |

返回值

示例

```python
#### 获取SW1汽车行业的成分股
from xtquant import xtdata

sector = xtdata.get_stock_list_in_sector('SW1汽车')
print(sector)


```

```python
['000030.SZ', '000338.SZ', '000550.SZ',....]

```



---

### #可转债数据

**来源**: [https://dict.thinktrader.net/dictionary/bond.html](https://dict.thinktrader.net/dictionary/bond.html)



##### #可转债数据

###### #获取可转债信息

可转债信息函数中，我们能够提供一系列重要的可转债详情。这些信息包括最新的转股价格，相关正股的代码，发行时的价格，总共发行的金额，强制赎回的价格，以及到期时的赎回价等关键参数。这些详细且全面的数据帮助投资者更好地理解和评估可转债的潜在值和风险，从而进行更明智的投资决策。

提示

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
#### 下载转债信息
xtdata.download_cb_data()
#### 获取转债信息
xtdata.get_cb_info(bond_code)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| bond_code | string | 合约代码 |

返回

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| bondCode | str | 可转债代码 |
| bondName | str | 可转债简称 |
| stockCode | str | 正股代码 |
| stockName | str | 正股简称 |
| bondMaturity | float | 发行年限 |
| bondParvalue | float | 面值 |
| bondIssuePrice | float | 发行价格 |
| bondIssueSize | float | 发行总额（元） |
| bondReMainSize | float | 债券余额（元） |
| bondValueDate | int | 起息日期 |
| bondMaturityDate | int | 到期日期 |
| bondRateType | str | 利率类型 |
| bondCouponRate | float | 票面利率 |
| bondAddRate | float | 补偿利率 |
| bondPayPerYear | int | 年付息次数 |
| bondListDate | int | 上市日期 |
| delistDate | int | 摘牌日 |
| bondExchange | str | 上市地点 |
| convStartDate | int | 转股起始日，转股日 |
| convEndDate | int | 转股截止日 |
| firstConvPrice | float | 初始转股价 |
| bondConvPrice | float | 最新转股价 |
| rateClause | str | 利率说明 |
| forceRedeemTradeDate | int | 强赎最后交易日 |
| forceRedeemConvDate | int | 强赎最后转股日 |
| forceRedeemPrice | float | 强赎价格 |
| triggerForceRedeemPrice | float | 强赎触发价 |
| triggerRepurchasePrice | float | 回售触发价 |
| expireRedeemPrice | float | 到期赎回价 |
| analYTM | float | 纯债YTM(%) |
| analPTM | float | 剩余期限 |
| analAccruedinterst | float | 应计利息 |
| analStrbvalue | float | 纯债价值 |
| analStrbpremium | float | 纯债溢价率(%) |
| analConvvalue | float | 转股价值 |
| analConvpremiumratio | float | 转股溢价率(%) |
| analDuration | float | 久期 |
| analConvexity | float | 凸性 |
| infoProvisiontype | str | 条款类型，多种类型时使用 "," 分隔 |
| termYear | float | 债券期限（年） |
| interestType | int | 付息利率品种,1-浮动利率，2-固定利率，3-累进利率 |
| level | str | 债券评级 |
| forceRedeemPriceRatio | float | 强赎触发比(%) |
| redeemTerms | str | 强赎条款 |
| nextPutDate | int | 回售起始日 |
| putPrice | float | 回售价 |
| putConvertPriceRatio | float | 回售触发比(%) |
| putTerms | str | 回售条款 |
| triggerAdjustPrice | float | 下修触发价 |
| adjustPriceRatio | float | 下修触发比(%) |
| adjustTerms | str | 下修条款 |
| ytm | float | 到期收益率(%) |
| redeemStatus | str | 强赎状态 |
| adjustStatus | str | 下修状态 |
| readjustDate | int | 下修重算起始日 |
| regProvince | str | 所属省份 |

示例：

```python
#### coding=utf-8
from xtquant import xtdata
#### 下载转债信息
xtdata.download_cb_data()
#### 获取转债信息
cb_info = xtdata.get_cb_info("123219.SZ")
print(cb_info)

```

```python
{'bondCode': '123219.SZ',
 'bondName': '宇瞳转债',
 'stockCode': '300790.SZ',
 'stockName': '宇瞳光学',
 'bondMaturity': 6.0,
 'bondParvalue': 100.0,
 'bondIssuePrice': 100.0,
 'bondIssueSize': 600000000.0,
 'bondReMainSize': 600000000.0,
 'bondValueDate': 20230811,
 'bondMaturityDate': 20290811,
 'bondRateType': '',
 'bondCouponRate': 0.3,
 'bondAddRate': 0.0,
 'bondPayPerYear': 0,
 'bondListDate': 20230829,
 'delistDate': 20290810,
 'bondExchange': '',
 'convStartDate': 20240219,
 'convEndDate': 20290810,
 'firstConvPrice': 15.29,
 'bondConvPrice': 15.32,
 'rateClause': '',
 'forceRedeemTradeDate': 0,
 'forceRedeemConvDate': 0,
 'forceRedeemPrice': 0.0,
 'triggerForceRedeemPrice': 19.916,
 'triggerRepurchasePrice': 10.724000000000002,
 'expireRedeemPrice': 0.0,
 'analYTM': 0.0,
 'analPTM': 5.737,
 'analAccruedinterst': 0.0,
 'analStrbvalue': 0.0,
 'analStrbpremium': 0.0,
 'analConvvalue': 0.0,
 'analConvpremiumratio': 0.0,
 'analDuration': 0.0,
 'analConvexity': 0.0,
 'infoProvisiontype': '',
 'termYear': 6.0,
 'interestType': 0,
 'level': 'A+',
 'forceRedeemPriceRatio': 130.0,
 'redeemTerms': '在本次发行可转换公司债券的转股期内，当下述两种情形的任意一种出现时，公司有权决定按照债券面值加当期应计利息的价格赎回全部或部分未转股的可转换公司债券：①在转股期内，如果公司股票在任何连续30个交易日中至少有15个交易日的收盘价格不低于当期转股价格的130%（含130%）；②当本次发行的可转换公司债券未转股的票面总金额不足3,000万元时。当期应计利息的计算公式为：IA=B×i×t/365其中：IA为当期应计利息；B为本次发行的可转换公司债券持有人持有的将赎回的可转换公司债券票面总金额；i为可转换公司债券当年票面利率；t为计息天数，即从上一个付息日起至本计息年度赎回日止的实际日历天数（算头不算尾）。若在前述30个交易日内发生过因除权、除息等引起公司转股价格调整的情形，则在调整前的交易日按调整前的转股价格和收盘价格计算，在调整后的交易日按调整后的转股价格和收盘价格计算。',
 'nextPutDate': 20270811,
 'putPrice': 100.0,
 'putConvertPriceRatio': 70.0,
 'putTerms': '（1）有条件回售条款在本次发行的可转换公司债券最后两个计息年度，如果公司股票在任何连续30个交易日的收盘价格低于当期转股价的70%时，可转换公司债券持有人有权将其持有的可转换公司债券全部或部分按面值加上当期应计利息的价格回售给公司。若在上述交易日内发生过转股价格因发生送红股、转增股本、增发新股、配股以及派发现金股利等情况（不包括因本次发行的可转换公司债券转股而增加的股本）而调整的情形，则在调整前的交易日按调整前的转股价格和收盘价格计算，在调整后的交易日按调整后的转股价格和收盘价格计算。如果出现转股价格向下修正的情况，则上述“连续30个交易日”须从转股价格调整之后的第一个交易日起重新计算。本次发行的可转换公司债券最后两个计息年度，可转换公司债券持有人在每年回售条件首次满足后可按上述约定条件行使回售权一次，若在首次满足回售条件而可转换公司债券持有人未在公司届时公告的回售申报期内申报并实施回售的，该计息年度不能再行使回售权，可转换公司债券持有人不能多次行使部分回售权。（2）附加回售条款若公司本次发行的可转换公司债券募集资金投资项目的实施情况与公司在募集说明书中的承诺情况相比出现重大变化，根据中国证监会的相关规定被视作改变募集资金用途或被中国证监会认定为改变募集资金用途的，可转换公司债券持有人享有一次回售的权利。可转换公司债券持有人有权将其持有的可转换公司债券全部或部分按债券面值加上当期应计利息价格回售给公司。可转换公司债券持有人在附加回售条件满足后，可以在公司公告后的附加回售申报期内进行回售，该次附加回售申报期内不实施回售的，自动丧失该回售权，不应再行使附加回售权。',
 'triggerAdjustPrice': 13.022,
 'adjustPriceRatio': 85.0,
 'adjustTerms': '在本次发行的可转换公司债券存续期间，当公司股票在任意连续30个交易日中至少有15个交易日的收盘价低于当期转股价格的85%时，公司董事会有权提出转股价格向下修正方案并提交公司股东大会审议表决。上述方案须经出席会议的股东所持表决权的三分之二以上通过方可实施。股东大会进行表决时，持有本次发行的可转换公司债券的股东应当回避。修正后的转股价格应不低于本次股东大会召开日前20个交易日公司股票交易均价和前1个交易日公司股票交易均价之间的较高者。同时，修正后的转股价格不得低于最近一期经审计的每股净资产值和股票面值。若在前述30个交易日内发生过因除权、除息等引起公司转股价格调整的情形，则转股价格调整日前的交易日按调整前的转股价格和收盘价计算，在转股价格调整日及之后的交易日按调整后的转股价格和收盘价计算。（2）修正程序如公司决定向下修正转股价格时，公司须在中国证监会指定的信息披露报刊及互联网网站上刊登股东大会决议公告，公告修正幅度和股权登记日及暂停转股期间（如需）等有关信息。从股权登记日后的第一个交易日（即转股价格修正日），开始恢复转股申请并执行修正后的转股价格。若转股价格修正日为转股申请日或之后，转换股份登记日之前，该类转股申请应按修正后的转股价格执行。',
 'ytm': 0.0,
 'redeemStatus': '0/15 | 30',
 'adjustStatus': '0/15 | 30',
 'readjustDate': 0,
 'regProvince': '广东省'}

```

###### #获取可转债合约信息

此函数被设计为专门用于单一转债的查询，能够提供详尽的转债信息。通过使用这个函数，您可以获取到深度的特定转债数据，包括其涨跌停价格、上市日期、退市日期和期权到期日等关键信息。这种全面的信息将成为您理解和分析转债历史趋势以及当前状态的有力工具。

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
xtdata.get_instrument_detail(stock_code)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| stock_code | string | 合约代码 |

返回值

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| ExchangeID | str | 合约市场代码 |
| InstrumentID | str | 合约代码 |
| ProductID | str | 合约的品种ID(期货) |
| ProductName | str | 合约的品种名称(期货) |
| CreateDate | str | 上市日期(期货) |
| OpenDate | str | IPO日期(股票) |
| ExpireDate | int | 退市日或者到期日 |
| PreClose | float | 前收盘价格 |
| SettlementPrice | float | 前结算价格 |
| UpStopPrice | float | 当日涨停价 |
| DownStopPrice | float | 当日跌停价 |
| FloatVolume | float | 流通股本（单位：股） |
| TotalVolume | float | 总股本（单位：股） |
| LongMarginRatio | float | 多头保证金率 |
| ShortMarginRatio | float | 空头保证金率 |
| PriceTick | float | 最小价格变动单位 |
| VolumeMultiple | int | 合约乘数(对期货以外的品种，默认是1) |
| MainContract | int | 主力合约标记，1、2、3分别表示第一主力合约，第二主力合约，第三主力合约 |
| LastVolume | int | 昨日持仓量 |
| InstrumentStatus | int | 合约已停牌日期（停牌第一天值为0，第二天为1，以此类推。注意，正常交易的股票该值也是0）获取股票停牌状态参考get_full_tick在新窗口打开openInt字段在新窗口打开 |
| IsTrading | bool | 合约是否可交易 |
| IsRecent | bool | 是否是近月合约 |

示例：

```python
#### coding=utf-8
from xtquant import xtdata
code_detail = xtdata.get_instrument_detail('123219.SZ')
print(code_detail)

```

```python
{'ExchangeID': 'SZ',
 'InstrumentID': '123219',
 'InstrumentName': '宇瞳转债',
 'ProductID': '',
 'ProductName': '',
 'ExchangeCode': '123219',
 'UniCode': '123219',
 'CreateDate': '0',
 'OpenDate': '20230829',
 'ExpireDate': 99999999,
 'PreClose': 122.828,
 'SettlementPrice': 122.828,
 'UpStopPrice': 147.394,
 'DownStopPrice': 98.262,
 'FloatVolume': 6000000.0,
 'TotalVolume': 6000000.0,
 'LongMarginRatio': 1.7976931348623157e+308,
 'ShortMarginRatio': 1.7976931348623157e+308,
 'PriceTick': 0.001,
 'VolumeMultiple': 1,
 'MainContract': 2147483647,
 'LastVolume': 2147483647,
 'InstrumentStatus': 0,
 'IsTrading': False,
 'IsRecent': False,
 'ProductTradeQuota': 1,
 'ContractTradeQuota': 0,
 'ProductOpenInterestQuota': 14592,
 'ContractOpenInterestQuota': 0}

```

###### #获取可转债行情

为了获取转债的日线/1m/1d的k数据，以通过数据订阅形式获取最新行情subscribe_quote。如果您需要获取历史数据，可以使用download_history_data函数下载相关数据，然后使用get_market_data_ex函数提取所需的信息。这样，使用者就能获得最新和详细的转债最新数据，有助于做出更精准的投资决策。

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
#### 订阅指定合约最新行情
xtdata.subscribe_quote(stock_code, period='', start_time='', end_time='', count=0, callback=None)
#### 下载指定合约历史行情
xtdata.download_history_data(stock_code, period, start_time='', end_time='')
#### 获取指定合约历史行情
xtdata.get_market_data_ex(field_list = [], stock_list = [], period = '', start_time = '', end_time = '', count = -1, dividend_type = 'none', fill_data = True)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| stock_code | str | 股票代码 |
| start_time | str | 开始时间格式YYYYMMDD/YYYYMMDDhhmmss |
| end_time | str | 结束时间 |
| count | int | 数量 -1全部/n: 从结束时间向前数n个 |
| period | str | 周期 分笔"tick" 分钟线"1m"/"5m" 日线"1d" |

| 参数名称 | 类型 | 描述 |
| --- | --- | --- |
| field_list | list | 表示所有字段。不同的数据周期，取值范围有所不同。 |
| stock_list | list | 合约代码列表 |
| period | str | 数据周期，默认是当前主图周期。可选值如下： 'tick' (分笔线)， '1d' (日线)， '1m' (1分钟线)， '5m' (5分钟线)， '15m' (15分钟线)， 'l2quote' (Level2行情快照)， 'l2quoteaux' (Level2行情快照补充)， 'l2order' (Level2逐笔委托)， 'l2transaction' (Level2逐笔成交)，'l2transactioncount' (Level2大单统计)， 'l2orderqueue' (Level2委买委卖队列) |
| start_time | str | 开始时间。为空时默认为最早时间。时间格式为'20201231'或'20201231093000' |
| end_time | str | 结束时间。为空时默认为最新时间。时间格式为'20201231'或'20201231235959' |
| count | int | 数据最大个数。-1表示不做个数限制 |
| dividend_type | str | 复权方式，默认是当前主图复权方式。可选值包括： 'none' (不复权)， 'front'(前复权)， 'back' (后复权)， 'front_ratio' (等比前复权)， 'back_ratio' (等比后复权) |
| fill_data | bool | 停牌填充方式 |

返回值

```python
#### coding=utf-8
from xtquant import xtdata
#### 订阅指定合约最新行情
xtdata.subscribe_quote('123219.SZ', period='1m', start_time='', end_time='20231026150000', count=1, callback=None)
#### 下载指定合约历史行情
xtdata.download_history_data('123219.SZ', '1m', '20231026093000', '20231026150000')
#### 获取指定合约历史行情
min_data = xtdata.get_market_data_ex(field_list=[], stock_list=['123219.SZ'], period='1m', start_time='', end_time='20231026150000', count=10, dividend_type='none', fill_data=True)
print(min_data)


```

```python
{'123219.SZ':                          time     open  ...  preClose  suspendFlag
20231026111800  1698290280000  121.398  ...   121.380            0
20231026111900  1698290340000  121.269  ...   121.229            0
20231026112000  1698290400000  121.269  ...   121.269            0
20231026112100  1698290460000  121.269  ...   121.269            0
20231026112200  1698290520000  121.269  ...   121.269            0
20231026112300  1698290580000  121.269  ...   121.269            0
20231026112400  1698290640000  121.265  ...   121.269            0
20231026112500  1698290700000  121.465  ...   121.468            0
20231026112600  1698290760000  121.461  ...   121.356            0
20231026112700  1698290820000  121.352  ...   121.461            0

[10 rows x 11 columns]}

```



---

### #获取基金数据

**来源**: [https://dict.thinktrader.net/dictionary/floorfunds.html](https://dict.thinktrader.net/dictionary/floorfunds.html)



##### #获取基金数据

此函数被设计为只支持单一基金查询，用于获取详细的股票信息。该函数可以让您接收关于特定基金的深度信息，包括但不限于其涨跌停价格、上市日期、退市日期以及期权到期日等重要数据。这将为您提供详尽的信息，以便更好地理解并分析股票的历史和现状。

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
xtdata.get_instrument_detail(stock_code)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| stock_code | string | 合约代码 |

返回值

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| ExchangeID | str | 合约市场代码 |
| InstrumentID | str | 合约代码 |
| ProductID | str | 合约的品种ID(期货) |
| ProductName | str | 合约的品种名称(期货) |
| CreateDate | str | 上市日期(期货) |
| OpenDate | str | IPO日期(股票) |
| ExpireDate | int | 退市日或者到期日 |
| PreClose | float | 前收盘价格 |
| SettlementPrice | float | 前结算价格 |
| UpStopPrice | float | 当日涨停价 |
| DownStopPrice | float | 当日跌停价 |
| FloatVolume | float | 流通股本（单位：股） |
| TotalVolume | float | 总股本（单位：股） |
| LongMarginRatio | float | 多头保证金率 |
| ShortMarginRatio | float | 空头保证金率 |
| PriceTick | float | 最小价格变动单位 |
| VolumeMultiple | int | 合约乘数(对期货以外的品种，默认是1) |
| MainContract | int | 主力合约标记，1、2、3分别表示第一主力合约，第二主力合约，第三主力合约 |
| LastVolume | int | 昨日持仓量 |
| InstrumentStatus | int | 合约已停牌日期（停牌第一天值为0，第二天为1，以此类推。注意，正常交易的股票该值也是0）获取股票停牌状态参考get_full_tick在新窗口打开openInt字段在新窗口打开 |
| IsTrading | bool | 合约是否可交易 |
| IsRecent | bool | 是否是近月合约 |

```python
#### coding=utf-8
from xtquant import xtdata
code_detail = xtdata.get_instrument_detail('159733.SZ')
print(code_detail)

```

```python
{'ExchangeID': 'SZ',
 'InstrumentID': '159733',
 'InstrumentName': '消费电子50ETF',
 'ProductID': '',
 'ProductName': '',
 'CreateDate': '0',
 'OpenDate': '20210929',
 'ExpireDate': 99999999, 
 'PreClose': 0.6950000000000001, 
 'SettlementPrice': 0.6941, 
 'UpStopPrice': 0.765, 
 'DownStopPrice': 0.626, 
 'FloatVolume': 41156925.0, 
 'TotalVolume': 41156925.0, 
 'LongMarginRatio': 1.7976931348623157e+308, 
 'ShortMarginRatio': 1.7976931348623157e+308, 
 'PriceTick': 0.001,
 'VolumeMultiple': 1, 
 'MainContract': 2147483647, 
 'LastVolume': 2147483647, 
 'InstrumentStatus': 0, 
 'IsTrading': False, 
 'IsRecent': False, 
 'ProductTradeQuota': 0, 
 'ContractTradeQuota': 0, 
 'ProductOpenInterestQuota': 0, 
 'ContractOpenInterestQuota': 0}

```

##### #ETF申赎清单

提示

调用方法

```python

from xtquant import xtdata

xtdata.get_etf_info()


```

参数

None

返回值

一个多层嵌套的dict

现金替代标志：

深市ETF的成分股现金替代标记取值范围

沪市ETF的成分股现金替代标记取值范围

是否需要公布IOPV:

申购的允许情况:

赎回的允许情况:

```python
from xtquant import xtdata

xtdata.download_etf_info()

all_etf_info = xtdata.get_etf_info()

print(list(all_etf_info.keys())[:20]) # 打印第一层key

target_etf_info = all_etf_info["510050.SH"]

print(target_etf_info.keys()) # 打印第二层key

data = target_etf_info["成份股信息"]

print(data[:10]) # 打印成份股信息


```

```python
['515110.SH', '515020.SH', '515330.SH', '513750.SH', '513220.SH', '512800.SH', '513190.SH', '513660.SH', '513860.SH', '513200.SH', '513360.SH', '513310.SH', '513560.SH', '515310.SH', '513550.SH', '513590.SH', '513330.SH', '513700.SH', '513880.SH', '513530.SH']

dict_keys(['market', 'stock', '基金代码', '基金名称', '现金差额', '最小申购、赎回单位净值', '基金份额净值', '预估现金差额', '现金替代比例上限', '是否需要公布IOPV', '最小申购、赎回单位', '申购的允许情况', '赎回的允许情况', '申购上限', '赎回上限', '成份股信息'])

[{'成份股代码': '600010.SH', '成份股名称': '包钢股份', '成份股数量': 7900, '现金替代标志': 1, '申购现金替代溢价比率': 0.1, '申购替代金额': 0.0, '赎回现金替代折价比率': 0.0, '赎回替代金额': 0.0, '成份股所属市场': 'SH', '映射代码': '', '是否实物对价申赎': 0, '占净值比例': 0.0, '持股数': 0, '持仓市值': 0.0}, {'成份股代码': '600028.SH', '成份股名称': '中国石化', '成份股数量': 6600, '现金替代标志': 1, '申购现金替代溢价比率': 0.1, '申购替代金额': 0.0, '赎回现金替代折价比率': 0.0, '赎回替代金额': 0.0, '成份股所属市场': 'SH', '映射代码': '', '是否实物对价申赎': 0, '占净值比例': 0.0, '持股数': 0, '持仓市值': 0.0}, {'成份股代码': '600030.SH', '成份股名称': '中信证券', '成份股数量': 3400, '现金替代标志': 1, '申购现金替代溢价比率': 0.1, '申购替代金额': 0.0, '赎回现金替代折价比率': 0.0, '赎回替代金额': 0.0, '成份股所属市场': 'SH', '映射代码': '', '是否实物对价申赎': 0, '占净值比例': 0.0, '持股数': 0, '持仓市值': 0.0}, {'成份股代码': '600031.SH', '成份股名称': '三一重工', '成份股数量': 2100, '现金替代标志': 1, '申购现金替代溢价比率': 0.1, '申购替代金额': 0.0, '赎回现金替代折价比率': 0.0, '赎回替代金额': 0.0, '成份股所属市场': 'SH', '映射代码': '', '是否实物对价申赎': 0, '占净值比例': 0.0, '持股数': 0, '持仓市值': 0.0}, {'成份股代码': '600036.SH', '成份股名称': '招商银行', '成份股数量': 4300, '现金替代标志': 1, '申购现金替代溢价比率': 0.1, '申购替代金额': 0.0, '赎回现金替代折价比率': 0.0, '赎回替代金额': 0.0, '成份股所属市场': 'SH', '映射代码': '', '是否实物对价申赎': 0, '占净值比例': 0.0, '持股数': 0, '持仓市值': 0.0}, {'成份股代码': '600048.SH', '成份股名称': '保利发展', '成份股数量': 2500, '现金替代标志': 1, '申购现金替代溢价比率': 0.1, '申购替代金额': 0.0, '赎回现金替代折价比率': 0.0, '赎回替代金额': 0.0, '成份股所属市场': 'SH', '映射代码': '', '是否实物对价申赎': 0, '占净值比例': 0.0, '持股数': 0, '持仓市值': 0.0}, {'成份股代码': '600050.SH', '成份股名称': '中国联通', '成份股数量': 6600, '现金替代标志': 1, '申购现金替代溢价比率': 0.1, '申购替代金额': 0.0, '赎回现金替代折价比率': 0.0, '赎回替代金额': 0.0, '成份股所属市场': 'SH', '映射代码': '', '是否实物对价申赎': 0, '占净值比例': 0.0, '持股数': 0, '持仓市值': 0.0}, {'成份股代码': '600089.SH', '成份股名称': '特变电工', '成份股数量': 1700, '现金替代标志': 1, '申购现金替代溢价比率': 0.1, '申购替代金额': 0.0, '赎回现金替代折价比率': 0.0, '赎回替代金额': 0.0, '成份股所属市场': 'SH', '映射代码': '', '是否实物对价申赎': 0, '占净值比例': 0.0, '持股数': 0, '持仓市值': 0.0}, {'成份股代码': '600104.SH', '成份股名称': '上汽集团', '成份股数量': 1600, '现金替代标志': 1, '申购现金替代溢价比率': 0.1, '申购替代金额': 0.0, '赎回现金替代折价比率': 0.0, '赎回替代金额': 0.0, '成份股所属市场': 'SH', '映射代码': '', '是否实物对价申赎': 0, '占净值比例': 0.0, '持股数': 0, '持仓市值': 0.0}, {'成份股代码': '600111.SH', '成份股名称': '北方稀土', '成份股数量': 900, '现金替代标志': 1, '申购现金替代溢价比率': 0.1, '申购替代金额': 0.0, '赎回现金替代折价比率': 0.0, '赎回替代金额': 0.0, '成份股所属市场': 'SH', '映射代码': '', '是否实物对价申赎': 0, '占净值比例': 0.0, '持股数': 0, '持仓市值': 0.0}]


```

##### #基金份额参考净值

函数是一个特定于Python的内部函数，它旨在获得基金的份额参考净值（IOPV - Indicative Optimized Portfolio Value）。使用此函数，可以轻松获取ETF（交易型开放式指数基金）当前的估算净值，帮助投资者了解基金及其底层资产的实时价值，从而进行更准确的投资决策。

调用方法

```python
get_etf_iopv(stock_code)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| stock_code | string | 合约代码 |

返回值

```python
#### coding:gbk
def init(C):
	pass
	
def handlebar(C):
	print(get_etf_iopv("510050.SH"))

```

```python
2.3079

```

##### #【🔔迅投研专属】基金实时申赎数据

提示

###### #原生python

调用方法

```python
from xtquant import xtdata
xtdata.download_history_data(stock, 'etfstatistics', start_time, end_time, incrementally = True)
data = xtdata.get_market_data_ex([], stock_list, period = 'etfstatistics', start_time = "", end_time = "")

```

参数除period参数需指定为etfstatistics外，其余参数于 get_market_data_ex 函数一致

返回值

分两种，当使用gmd_ex函数获取时:

当使用callback函数时：

示例

```python
import datetime
from xtquant import xtdata
from datetime import datetime

start_time = datetime.now().strftime("%Y%m%d")
end_time = ''
print('start_time:', start_time, ' end_time:', end_time)
stock_list = ['159001.SZ', '159003.SZ', '159005.SZ', '159150.SZ', '159306.SZ', '159309.SZ', '159502.SZ']
for stock in stock_list:
    '''下载etf实时申赎信息'''
    xtdata.download_history_data(stock, 'etfstatistics', start_time, end_time, incrementally = True)
    print('download finished ' + stock)

data = xtdata.get_market_data_ex([], stock_list, 'etfstatistics', start_time, end_time, -1)
#### 打印"159001.SZ"最后5条数据
print(data["159001.SZ"].iloc[-5:])


def f(data):
  print(data)

for i in stock_list:
    xtdata.subscribe_quote(i,period="etfstatistics",callback=f)


```

```python
#### 打印"159001.SZ"最后5条数据
time	申购笔数	申购数量	申购金额	赎回笔数	赎回数量	赎回金额
17628	1721629992000	417	647341.0	0.0	84	890490.0	0.0
17629	1721629995000	417	647341.0	0.0	84	890490.0	0.0
17630	1721630001000	417	647341.0	0.0	84	890490.0	0.0
17631	1721630007000	417	647341.0	0.0	84	890490.0	0.0
17632	1721630019000	417	647341.0	0.0	84	890490.0	0.0


```

```python

{'159150.SZ': [{'time': 1721630379000, 'buyNumber': 0, 'buyAmount': 0.0, 'buyMoney ': 0.0, 'sellNumber': 2, 'sellAmount': 2000000.0, 'sellMoney': 0.0}]}
{'159502.SZ': [{'time': 1721630379000, 'buyNumber': 1, 'buyAmount': 1000000.0, 'buyMoney ': 0.0, 'sellNumber': 0, 'sellAmount': 0.0, 'sellMoney': 0.0}]}
{'159003.SZ': [{'time': 1721630382000, 'buyNumber': 9, 'buyAmount': 10022.0, 'buyMoney ': 0.0, 'sellNumber': 21, 'sellAmount': 33857.0, 'sellMoney': 0.0}]}
{'159502.SZ': [{'time': 1721630382000, 'buyNumber': 1, 'buyAmount': 1000000.0, 'buyMoney ': 0.0, 'sellNumber': 0, 'sellAmount': 0.0, 'sellMoney': 0.0}]}
{'159309.SZ': [{'time': 1721630382000, 'buyNumber': 0, 'buyAmount': 0.0, 'buyMoney ': 0.0, 'sellNumber': 1, 'sellAmount': 1000000.0, 'sellMoney': 0.0}]}
{'159005.SZ': [{'time': 1721630382000, 'buyNumber': 37, 'buyAmount': 2670.0, 'buyMoney ': 0.0, 'sellNumber': 39, 'sellAmount': 30663.0, 'sellMoney': 0.0}]}


```

##### #获取场内基金tick数据

要获取场内基金的tick数据，您需要先进行数据订阅subscribe_quote以获取最新的tick数据。如果您需要获取历史数据，可以使用download_history_data函数下载相关数据，然后使用get_market_data_ex函数提取所需的信息。这两个函数的组合可以帮助您获取即时和历史的场内基金数据，使您能够对市场情况有更全面、准确的了解，并帮助您做出更明智的投资决策。

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
#### 订阅指定合约最新行情
xtdata.subscribe_quote(stock_code, period='', start_time='', end_time='', count=0, callback=None)
#### 下载指定合约历史行情
xtdata.download_history_data(stock_code, period, start_time='', end_time='')
#### 获取指定合约历史行情
xtdata.get_market_data_ex(field_list = [], stock_list = [], period = '', start_time = '', end_time = '', count = -1, dividend_type = 'none', fill_data = True)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| stock_code | str | 股票代码 |
| start_time | str | 开始时间格式YYYYMMDD/YYYYMMDDhhmmss |
| end_time | str | 结束时间 |
| count | int | 数量 -1全部/n: 从结束时间向前数n个 |
| period | str | 周期 分笔"tick" 分钟线"1m"/"5m" 日线"1d" |

| 参数名称 | 类型 | 描述 |
| --- | --- | --- |
| field_list | list | 表示所有字段。不同的数据周期，取值范围有所不同。 |
| stock_list | list | 合约代码列表 |
| period | str | 数据周期，默认是当前主图周期。可选值如下： 'tick' (分笔线)， '1d' (日线)， '1m' (1分钟线)， '5m' (5分钟线)， '15m' (15分钟线)， 'l2quote' (Level2行情快照)， 'l2quoteaux' (Level2行情快照补充)， 'l2order' (Level2逐笔委托)， 'l2transaction' (Level2逐笔成交)，'l2transactioncount' (Level2大单统计)， 'l2orderqueue' (Level2委买委卖队列) |
| start_time | str | 开始时间。为空时默认为最早时间。时间格式为'20201231'或'20201231093000' |
| end_time | str | 结束时间。为空时默认为最新时间。时间格式为'20201231'或'20201231235959' |
| count | int | 数据最大个数。-1表示不做个数限制 |
| dividend_type | str | 复权方式，默认是当前主图复权方式。可选值包括： 'none' (不复权)， 'front'(前复权)， 'back' (后复权)， 'front_ratio' (等比前复权)， 'back_ratio' (等比后复权) |
| fill_data | bool | 停牌填充方式 |

返回值

```python
#### coding=utf-8
from xtquant import xtdata
#### 订阅指定合约最新行情
xtdata.subscribe_quote('513330.SH', period='tick', start_time='', end_time='20231026150000', count=1, callback=None)
#### 下载指定合约历史行情
xtdata.download_history_data('513330.SH', 'tick', '20231026093000', '20231026150000')
#### 获取指定合约历史行情
tick_data = xtdata.get_market_data_ex(field_list=[], stock_list=['513330.SH'], period='tick', start_time='', end_time='20231026150000', count=10, dividend_type='none', fill_data=True)
print(tick_data)


```

```python
{'513330.SH':                          time  lastPrice  ...  settlementPrice  transactionNum
20231026111832  1698290312000      0.372  ...              0.0           28429
20231026111835  1698290315000      0.372  ...              0.0           28430
20231026111838  1698290318000      0.372  ...              0.0           28432
20231026111841  1698290321000      0.372  ...              0.0           28433
20231026111844  1698290324000      0.371  ...              0.0           28434
20231026111847  1698290327000      0.372  ...              0.0           28436
20231026111850  1698290330000      0.372  ...              0.0           28439
20231026111853  1698290333000      0.372  ...              0.0           28439
20231026111856  1698290336000      0.371  ...              0.0           28442
20231026111859  1698290339000      0.372  ...              0.0           28445

[10 rows x 18 columns]}

```

##### #基金列表

函数可以实时获取上市的场内基金、ETF（交易所交易基金）以及LOF（Listed Open-end Fund，列出的开放式基金）的列表。这个功能能帮助投资者了解当前上市并且可交易的基金合约，提供最新的数据支持，从而进行更精准的投资决策。

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
xtdata.get_stock_list_in_sector(sector_name)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| sector_name | str | 板块名 |

返回值

```python
#### coding=utf-8
from xtquant import xtdata
ret_sector_data = get_stock_list_in_sector('沪深基金') [:10]
print(ret_sector_data)

```

```python
['588400.SH', '518890.SH', '501208.SH', '516330.SH', '515020.SH', 
'513600.SH', '515860.SH', '510510.SH', '516900.SH', '510760.SH']

```



---

### #因子数据下载

**来源**: [https://dict.thinktrader.net/dictionary/xuntou_factor.html](https://dict.thinktrader.net/dictionary/xuntou_factor.html)



###### #因子数据下载

```python
from xtquant import xtdata

xtdata.download_metatable_data() # 更新因子列表

metainfo = xtdata.get_metatable_list() # 获取因子对照字典，结构是{英文因子表名:中文因子表名}

metainfo_rev = {v:k for k,v in metainfo.items()} # 转置使结构变为{中文因子表名:英文因子表名}

zn_factor_name = "质量类因子" 

xtdata.download_history_data('XXXXXX.XX', metainfo_rev[zn_factor_name], '', '', incrementally=False) # 下载质量类因子数据


```

###### #因子数据获取

#### #在python中获取

```python
import pandas as pd
import os
path = "{安装目录}\\datadir\\EP"

factor_name = "{factor_name}"

data_file = os.path.join(path,factor_name + "_Xdat2","data.fe")

factor_data = pd.read_feather(data_file)

print(factor_data)


```

#### #在因子公式中获取

```python
factor_type := '{因子分类}';
factor_name := '{因子名称}';

// 获取当前标的的因子值
factor_value :=EXTDATA2(factor_type,factor_name,'');

// 获取当前品种在该因子中的正序排名
factor_rank := EXTDATARANK2(factor_type,factor_name,'',0)

// 获取当前品种在该因子中,指定板块范围的正序排名
factor_rank := EXTDATABLOCKRANK2(factor_type,factor_name,'',0,'SW1农林牧渔')


```

##### #成长因子

| 参数 | 因子名称 | 因子说明 |
| --- | --- | --- |
| fin_cash_flow_growth | 筹资活动产生的现金流量净额增长率 | 反映公司通过筹资活动（如发行股票、债券等）获得的现金流量净额的增长率，体现融资能力的提升。 |
| net_profit_growth_parent | 归属母公司股东的净利润增长率 | 表明公司净利润中归属母公司股东部分的增长速度，是衡量公司核心盈利能力的重要指标。 |
| net_assets_growth | 净资产增长率 | 显示公司净资产（总资产减去总负债）的增长率，反映公司的资本积累和财务健康状况。 |
| total_profit_growth | 利润总额增长率 | 表示公司总利润的增长率，涵盖主营业务利润和非主营业务利润，是公司整体盈利能力的标志。 |

##### #基础因子

| 参数 | 因子名称 | 因子说明 |
| --- | --- | --- |
| fin_exp_ttm | 财务费用TTM | 公司在最近十二个月内（TTM）的财务费用总额，包括利息支出等。 |
| total_rev_ttm | 营业总收入TTM | 最近十二个月内公司的营业总收入，包括主营业务收入和其它业务收入。 |
| admin_exp_ttm | 管理费用TTM | 公司在最近十二个月内管理活动所产生的费用总额。 |
| net_profit_attr_shr_ttm | 归属于母公司股东的净利润TTM | 最近十二个月内归属于母公司股东的净利润总额。 |
| net_profit_ttm | 净利润TTM | 公司在最近十二个月内的净利润总额。 |
| op_rev_ttm | 营业收入TTM | 公司在最近十二个月内的主营业务收入总额。 |
| op_cost_ttm | 营业成本TTM | 公司在最近十二个月内的主营业务成本总额。 |
| op_profit_ttm | 营业利润TTM | 公司在最近十二个月内的营业利润，即营业收入减去营业成本和期间费用后的利润。 |
| non_op_inc_ttm | 营业外收入TTM | 公司在最近十二个月内与主营业务无关的收入总额。 |
| non_op_exp_ttm | 营业外支出TTM | 公司在最近十二个月内与主营业务无关的支出总额。 |
| non_op_net_inc_ttm | 营业外收支净额TTM | 公司在最近十二个月内营业外收入减去营业外支出的净额。 |
| total_profit_ttm | 利润总额TTM | 公司在最近十二个月内的总利润，包括营业利润和非营业利润。 |
| net_debt | 净债务 | 公司的总负债减去其现金和现金等价物的余额。 |
| ret_earnings | 留存收益 | 公司在最近十二个月内累积的未分配利润。 |
| net_wc | 净运营资本 | 公司的流动资产减去流动负债，反映公司短期偿债能力。 |
| fin_cash_flow_ttm | 筹资活动现金流量净额TTM | 最近十二个月内公司通过筹资活动产生的现金流量净额，包括借款、发行股票等活动。 |
| op_cash_flow_ttm | 经营活动现金流量净额TTM |  |
| impair_loss_ttm | 资产减值损失TTM | 最近十二个月内公司因资产价值下降而确认的损失总额。 |
| cf_mv_ratio | 现金流市值比 | 公司的经营现金流与市值的比例，反映公司现金流的充足度以及市场对其价值的评估是否合理。 |
| circ_market_value | 流通市值 | 公司已发行在外且可自由交易的股票的总市值。 |

##### #每股因子

| 参数 | 因子名称 | 因子说明 |
| --- | --- | --- |
| total_mv | 总市值 | 公司的总市值除以其总股本，反映每股的市场价值。 |
| op_cash_flow_ps | 每股经营活动产生的现金流量净额 | 公司经营活动产生的现金流量净额除以总股本，反映每股的现金生成能力。 |
| net_assets_ps | 每股净资产 | 公司的净资产除以总股本，反映每股拥有的资产净值。 |
| ret_earnings_ps | 每股留存收益 | 公司累积的未分配利润除以总股本，反映每股积累的未分配利润。 |
| eps_ttm | 每股收益TTM | 公司最近十二个月（TTM）的净利润除以总股本，反映每股的盈利水平。 |
| undist_profit_ps | 每股未分配利润 | 公司未分配利润除以总股本，反映每股可供分配的利润。 |
| cash_equiv_ps | 每股现金及现金等价物余额 | 公司持有的现金及现金等价物除以总股本，反映每股的现金持有量。 |
| op_profit_ps_ttm | 每股营业利润TTM | 公司最近十二个月（TTM）的营业利润除以总股本，反映每股的营业盈利能力。 |
| op_revenue_ps | 每股营业收入 | 公司的营业收入除以总股本，反映每股的销售收入。 |
| op_revenue_ps_ttm | 每股营业收入TTM | 公司最近十二个月（TTM）的营业收入除以总股本，反映每股的销售收入水平。 |
| total_op_revenue_ps | 每股营业总收入 | 公司的营业总收入除以总股本，反映每股的总销售收入。 |
| pb_ratio | 市净率 | 公司的股价除以每股净资产，反映市场对公司每股净资产的估值倍数。 |
| cap_reserve_ps | 每股资本公积金 | 公司的资本公积金除以总股本，反映每股的资本公积水平，资本公积金通常用于转增股本或弥补亏损。 |

##### #质量因子

| 参数 | 因子名称 | 因子说明 |
| --- | --- | --- |
| eq_ratio | 产权比率 | 公司负债总额与股东权益的比率，反映公司的资本结构和财务杠杆程度。 |
| non_curr_assets_ratio | 非流动资产比率 | 非流动资产占总资产的比例，反映公司长期投资的比重。 |
| sh_eq_ratio | 股东权益比率 | 股东权益占总资产的比例，反映公司自有资本的比重。 |
| fin_exp_to_rev_ratio | 财务费用与营业总收入之比 | 财务费用占营业总收入的比例，反映财务成本对收入的影响。 |
| eq_to_fixed_assets_ratio | 股东权益与固定资产比率 | 股东权益与固定资产的比率，反映固定资产的资金来源情况。 |
| op_cash_flow_to_tot_liab_ratio | 经营活动产生的现金流量净额与负债合计比率 | 经营活动现金流量净额与负债总额的比率，反映公司偿还债务的能力。 |
| op_cash_flow_to_rev_ratio | 经营活动产生的现金流量净额与营业收入之比 | 经营活动现金流量净额与营业收入的比率，反映经营现金的效率。 |
| op_cash_flow_to_enterprise_value_ratio_ttm | 经营活动产生的现金流量净额与企业价值之比TTM | 经营活动现金流量净额与企业价值的比率，反映现金流量对整个企业价值的贡献。 |
| op_cash_flow_growth_rate | 经营活动产生的现金流量净额增长率 | 经营活动现金流量净额的增长率，反映经营现金流的变动趋势。 |
| cash_to_liab_ratio | 现金流动负债比 | 现金及现金等价物与流动负债的比率，反映短期偿债能力。 |
| cash_flow_to_assets_ROA_diff | 现金流资产比和资产回报率之差 | 现金流与资产总额的比率减去资产回报率，反映现金流与资产回报之间的差异。 |
| debt_to_tot_assets_ratio | 债务总资产比 | 总债务与总资产的比率，反映公司的债务负担程度。 |
| lt_debt_to_wc_ratio | 长期负债与营运资金比率 | 长期负债与营运资金（流动资产-流动负债）的比率，反映长期债务对流动性的压力。 |
| lt_debt_to_tot_assets_ratio | 长期负债与资产总计之比 | 长期负债与总资产的比率，反映长期债务在总资产中的比重。 |
| lt_borrowings_to_tot_assets_ratio | 长期借款与资产总计之比 | 长期借款与总资产的比率，反映长期借款对总资产的影响。 |
| tot_asset_cash_recovery_ratio | 总资产现金回收率 | 经营活动现金流入与总资产的比率，反映资产转换成现金的能力。 |
| op_cash_flow_to_net_debt_ratio | 经营活动产生现金流量净额与净债务比率 | 经营活动现金流量净额与净债务的比率，反映偿还净债务的能力。 |
| net_profit_margin_on_sales | 销售净利率 | 净利润与销售收入的比率，反映销售收入转化为净利润的效率。 |
| inventory_turnover_ratio | 存货周转率 | 销售成本与平均存货的比率，反映存货的周转速度。 |
| days_sales_of_inventory | 存货周转天数 | 平均存货转化为销售所需的时间，反映存货的流动性。 |
| net_profit_cash_content | 净利润现金含量 | 经营活动现金流量净额与净利润的比率，反映净利润的质量。 |
| days_sales_outstanding | 应收账款周转天数 | 平均应收账款转化为现金所需的时间，反映应收账款的回收速度。 |
| AR_turnover_ratio | 应收账款周转率 | 营业收入与平均应收账款的比率，反映应收账款的周转速度。 |
| net_profit_after_extra_to_profit_ratio | 扣除非经常损益后的净利润与利润总额之比 | 扣除非经常性损益后的净利润与利润总额的比率，反映主营业务的盈利质量。 |
| admin_exp_to_rev_ratio | 管理费用与营业总收入之比 | 管理费用占营业总收入的比例，反映管理成本的效率。 |
| cash_ratio | 现金比率 | 现金及现金等价物与流动负债的比率，反映即时偿债能力。 |
| curr_assets_turnover_ratio_ttm | 流动资产周转率TTM | 流动资产与销售收入的比率，反映流动资产的使用效率。 |
| current_ratio | 流动比率 | 流动资产与流动负债的比率，反映短期偿债能力。 |
| tangible_net_worth_to_debt_ratio | 有形净值债务率 | 负债总额与扣除无形资产后的股东权益的比率，反映有形资产的债务负担。 |
| gross_profit_margin_growth_rate | 毛利率增长 | 毛利率的变化率，反映产品盈利能力的变化趋势。 |
| AR_index | 应收账款指数 | 应收账款相对于营业收入的变化率，反映应收账款管理的效率。 |
| sh_eq_turnover_ratio | 股东权益周转率 | 营业收入与股东权益的比率，反映股东权益的周转速度。 |

##### #动量因子

| 参数 | 因子名称 | 因子说明 |
| --- | --- | --- |
| aroon_up | Aroon指标上轨，反映价格上升的趋势强度。 |  |
| aroon_down | Aroon指标下轨 | 反映价格下降的趋势强度。 |
| bbic | BBI动量 | 基于多条均线的综合指标，反映价格动量。 |
| bear_power | 空头力道 | 反映市场下跌趋势的力量。 |
| bias5 | 5日乖离率 | 反映短期价格偏离均线的程度。 |
| bias10 | 10日乖离率 | 反映中期价格偏离均线的程度。 |
| bias20 | 20日乖离率 | 反映长期价格偏离均线的程度。 |
| bias60 | 60日乖离率 | 反映超长期价格偏离均线的程度。 |
| bull_power | 多头力道 | 反映市场上升趋势的力量。 |
| cci10 | 10日顺势指标 | 衡量价格偏离其统计平均值的程度。 |
| cci15 | 15日顺势指标 | 衡量价格偏离其统计平均值的程度。 |
| cci20 | 20日顺势指标 | 衡量价格偏离其统计平均值的程度。 |
| cci88 | 88日顺势指标 | 衡量价格偏离其统计平均值的程度。 |
| cr20 | CR指标 | 反映多空双方力量对比。 |
| mass | 梅斯线 | 反映价格趋势的强度和稳定性。 |
| plrc6 | 6日收盘价格与日期线性回归系数 | 反映短期价格趋势。 |
| plrc12 | 12日收盘价格与日期线性回归系数 | 反映中期价格趋势。 |
| plrc24 | 24日收盘价格与日期线性回归系数 | 反映长期价格趋势。 |
| price1m | 当前股价除以过去一个月股价均值再减1 | 反映近期动量。 |
| price3m | 当前股价除以过去三个月股价均值再减1 | 反映中期动量。 |
| price1y | 当前股价除以过去一年股价均值再减1 | 反映长期动量。 |
| roc12 | 12日变动速率(Price Rate of Change) | 反映价格变化率。 |
| roc120 | 120日变动速率(Price Rate of Change) | 反映价格变化率。 |
| roc6 | 6日变动速率(Price Rate of Change) | 反映价格变化率。 |
| roc60 | 60日变动速率(Price Rate of Change) | 反映价格变化率。 |
| single_day_vpt | 单日价量趋势 | 反映价格和成交量的关系。 |
| single_day_vpt_12 | 单日价量趋势12均值 | 反映中期价量趋势的平均。 |
| single_day_vpt_6 | 单日价量趋势6日均值 | 反映短期价量趋势的平均。 |
| trix10 | 10日终极指标TRIX | 反映价格变化的加速度。 |
| trix5 | 5日终极指标TRIX | 反映价格变化的加速度。 |

##### #风险因子

| 参数 | 因子名称 | 因子说明 |
| --- | --- | --- |
| variance20 | 20日年化收益方差 | 衡量短期内投资回报的波动程度。 |
| skewness_20 | 个股收益的20日偏度 | 反映收益分布的不对称性。 |
| kurtosis_20 | 个股收益的20日峰度 | 反映收益分布的尖峭程度或尾部厚度。 |
| sharpe_ratio_20 | 20日夏普比率 | 衡量每单位风险所获得的超额回报。 |
| variance60 | 60日年化收益方差 | 衡量中期投资回报的波动程度。 |
| skewness_60 | 个股收益的60日偏度 | 反映中期收益分布的不对称性。 |
| kurtosis_60 | 个股收益的60日峰度 | 反映中期收益分布的尖峭程度或尾部厚度。 |
| sharpe_ratio_60 | 60日夏普比率 | 衡量中期每单位风险所获得的超额回报。 |
| variance120 | 120日年化收益方差 | 衡量长期投资回报的波动程度。 |
| skewness_120 | 个股收益的120日偏度 | 反映长期收益分布的不对称性。 |
| kurtosis_120 | 个股收益的120日峰度 | 反映长期收益分布的尖峭程度或尾部厚度。 |
| sharpe_ratio_120 | 120日夏普比率 | 衡量长期每单位风险所获得的超额回报。 |

##### #技术因子

| 参数 | 因子名称 | 因子说明 |
| --- | --- | --- |
| boll_down | 下轨线（布林线）指标 | 反映价格的下限支撑位。 |
| boll_up | 上轨线（布林线）指标 | 反映价格的上限阻力位。 |
| emac5 | 5日指数移动均线 | 反映短期价格趋势。 |
| emac10 | 10日指数移动均线 | 反映中期价格趋势。 |
| emac12 | 12日指数移动均线 | 用于MACD计算。 |
| emac20 | 20日指数移动均线 | 反映中长期价格趋势。 |
| emac26 | 26日指数移动均线 | 用于MACD计算。 |
| emac120 | 120日指数移动均线 | 反映长期价格趋势。 |
| mac5 | 5日移动均线 | 反映短期价格趋势。 |
| mac10 | 10日移动均线 | 反映中期价格趋势。 |
| mac12 | 12日移动均线 | 用于某些技术分析策略。 |
| mac20 | 20日移动均线 | 反映中长期价格趋势。 |
| mac26 | 26日移动均线 | 用于某些技术分析策略。 |
| mac120 | 120日移动均线 | 反映长期价格趋势。 |
| macdc | 平滑异同移动平均线 | 通过比较两条移动均线的差值来预测趋势。 |
| mfi | 资金流量指标 | 衡量资金进出市场的强度。 |

##### #情绪因子

| 参数 | 因子名称 | 因子说明 |
| --- | --- | --- |
| vroc12 | 12日成交量变动速率 | 反映成交量变化的速度。 |
| tvma6 | 6日成交量加权移动均线 | 反映短期成交量的平均趋势。 |
| vema10 | 10日成交量指数移动均线 | 反映中期成交量的平滑趋势。 |
| vol5 | 5日成交量均值 | 反映短期平均成交量。 |
| vema12 | 12日成交量指数移动均线 | 反映成交量的中期趋势。 |
| tvma20 | 20日成交量加权移动均线 | 反映中长期成交量的平均趋势。 |
| davol5 | 5日成交量偏差 | 反映成交量与均值的偏离程度。 |
| wvad | 威廉变异离散量 | 反映价格与成交量的同步变化。 |
| mawvad | 移动平均威廉变异离散量 | 反映价格与成交量的平滑同步变化。 |
| vstd10 | 10日成交量标准差 | 反映成交量的波动性。 |
| atr14 | 14日平均真实波幅 | 反映价格波动的幅度。 |
| vol10 | 10日成交量均值 | 反映中期平均成交量。 |
| davol10 | 10日成交量偏差 | 反映成交量与均值的偏离程度。 |
| vstd20 | 20日成交量标准差 | 反映成交量的波动性。 |
| atr6 | 6日平均真实波幅 | 反映短期价格波动的幅度。 |
| vol20 | 20日成交量均值 | 反映中长期平均成交量。 |
| davol20 | 20日成交量偏差 | 反映成交量与均值的偏离程度。 |
| vdiff | 成交量差值 | 反映成交量的瞬时变化。 |
| vdea | 成交量差指数移动平均线 | 反映成交量差值的平滑趋势。 |
| vmacd | 成交量MACD | 通过比较不同周期的成交量移动平均线差值来识别买卖信号。 |
| br | 买盘力道 | 反映买盘成交量的强度。 |
| ar | 卖盘力道 | 反映卖盘成交量的强度。 |
| vol60 | 60日成交量均值 | 反映长期平均成交量。 |
| vol120 | 120日成交量均值 | 反映超长期平均成交量。 |
| vroc6 | 6日成交量变动速率 | 反映成交量变化的速度。 |
| tvstd20 | 20日成交量加权标准差 | 反映成交量的波动性。 |
| arbr | 买卖盘力道比 | 反映买卖盘强度的对比。 |
| money_flow_20 | 20日资金流向 | 反映资金进出市场的趋势。 |
| vema5 | 5日成交量指数移动均线 | 反映短期成交量的平滑趋势。 |
| vol240 | 240日成交量均值 | 反映极长期平均成交量。 |
| vema26 | 26日成交量指数移动均线 | 反映成交量的长期趋势。 |
| vosc | 量能震荡指标 | 反映成交量的波动趋势。 |
| tvstd6 | 6日成交量加权标准差 | 反映成交量的短期波动性。 |
| psy | 心理线 | 反映股票上涨天数占比，用以判断市场情绪的超买或超卖状态。 |



---

### #关于迅投指数计算规则的说明

**来源**: [https://dict.thinktrader.net/dictionary/indexes.html](https://dict.thinktrader.net/dictionary/indexes.html)



##### #关于迅投指数计算规则的说明

指数数据计算规则说明

迅投指数的计算规则为

##### #获取沪深指数数据

###### #获取指数代码列表

提示

为了获取指数合约列表,首先需要使用函数get_sector_list来获取需要查询的指数索引。具体的索引信息可以通过键入您感兴趣的索引名（例如："沪深指数"或"上证指数"）等获得。接下来，通过调用函数get_stock_list_in_sector并输入指定的索引名称，你就可以返回相应的指数合约列表。这部分合约列表包含了所有与特定指数相关的现有合约，这对于投资者在进行投资策略分析和决策时具有重要参考价值。

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
#### 获取板块列表
xtdata.get_sector_list()
#### 根据板块列表找查询指数索引名称
xtdata.get_stock_list_in_sector(sector_name)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| sector_name | string | 板块名称 |

返回

```python
#### coding=utf-8
from xtquant import xtdata
#### 获取板块列表
ret_sector_list = xtdata.get_sector_list()
print(f'获取板块目录: {ret_sector_list}')
#### 根据板块列表找查询指数索引名称
ret_sector_data = xtdata.get_stock_list_in_sector('沪深指数')
print(f'获取板块合约: {ret_sector_data}')

```

```python
#### 板块目录以列表形式,截取部分展示!
['上证指数', '上证新兴', '上证材料', '上证民企', '上证沪企', '上证流通', '上证海外', '上证消费', '上证环保', '上证电信', '上证能源', '上证资源', '上证转债', '上证金融', '上证银行', '上证高新', '上证龙头', '专利领先', '两融标的', '中关村50', '中关村60', '中关村A', '中创100', '中创100R', '中创400', '中创500', ...]


```

```python
#### 指数合约以列表形式返回,截取部分展示!
['000001.SH', '000002.SH', '000003.SH', '000004.SH', '000005.SH', '000006.SH', '000007.SH', '000008.SH', '000009.SH', '000010.SH', '000011.SH', '000012.SH', '000013.SH', '000015.SH', '000016.SH', '000017.SH', '000018.SH', '000019.SH', '000020.SH', '000021.SH', '000022.SH', '000025.SH', '000026.SH', '000027.SH', '000028.SH', '000029.SH', '000030.SH',...]


```

###### #获取指数成份股权重

如果你的本地环境中缺少合约权重数据，那么可以先通过函数download_index_weight进行数据下载。下载后,再使用get_index_weight函数来取得相关指数下各个合约的权重信息。这两步操作能帮助你获得详尽而全面的权重数据，进一步增强你对投资环境的理解和掌握，帮助做出更明智的投资决策。

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
#### 下载权重相关信息
xtdata.download_sector_data()
#### 获取权重相关信息
xtdata.get_index_weight(index_code)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| index_code | string | 指数代码 |

返回

```python
#### coding=utf-8
from xtquant import xtdata
#### 下载权重相关信息
xtdata.download_sector_data()
#### 获取权重相关信息
ret_weight_data = xtdata.get_index_weight('000300.SH')
print(ret_weight_data)

```

```python
{'000001.SZ': 0.583, '000002.SZ': 0.501, '000063.SZ': 0.61, '000069.SZ': 0.096, ...}

```

###### #获取指数行情数据

获取行情数据，最新行情需要数据订阅subscribe_quote。如果您需要获取历史数据，可以使用download_history_data函数下载相关数据，然后使用get_market_data_ex函数提取所需的信息。这样，使用者就能获得最新和详细的合约最新数据，有助于做出更精准的投资决策。

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
#### 订阅指定合约最新行情
xtdata.subscribe_quote(stock_code, period='', start_time='', end_time='', count=0, callback=None)
#### 下载指定合约历史行情
xtdata.download_history_data(stock_code, period, start_time='', end_time='')
#### 获取指定合约历史行情
xtdata.get_market_data_ex(field_list = [], stock_list = [], period = '', start_time = '', end_time = '', count = -1, dividend_type = 'none', fill_data = True)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| stock_code | str | 股票代码 |
| start_time | str | 开始时间格式YYYYMMDD/YYYYMMDDhhmmss |
| end_time | str | 结束时间 |
| count | int | 数量 -1全部/n: 从结束时间向前数n个 |
| period | str | 周期 分笔"tick" 分钟线"1m"/"5m" 日线"1d" |

| 参数名称 | 类型 | 描述 |
| --- | --- | --- |
| field_list | list | 表示所有字段。不同的数据周期，取值范围有所不同。 |
| stock_list | list | 合约代码列表 |
| period | str | 数据周期，默认是当前主图周期。可选值如下： 'tick' (分笔线)， '1d' (日线)， '1m' (1分钟线)， '5m' (5分钟线)， '15m' (15分钟线)， 'l2quote' (Level2行情快照)， 'l2quoteaux' (Level2行情快照补充)， 'l2order' (Level2逐笔委托)， 'l2transaction' (Level2逐笔成交)，'l2transactioncount' (Level2大单统计)， 'l2orderqueue' (Level2委买委卖队列) |
| start_time | str | 开始时间。为空时默认为最早时间。时间格式为'20201231'或'20201231093000' |
| end_time | str | 结束时间。为空时默认为最新时间。时间格式为'20201231'或'20201231235959' |
| count | int | 数据最大个数。-1表示不做个数限制 |
| dividend_type | str | 复权方式，默认是当前主图复权方式。可选值包括： 'none' (不复权)， 'front'(前复权)， 'back' (后复权)， 'front_ratio' (等比前复权)， 'back_ratio' (等比后复权) |
| fill_data | bool | 停牌填充方式 |

返回值

```python
#### coding=utf-8
from xtquant import xtdata
#### 获取迅投板块指数代码列表
xt_sector_index_list = xtdata.get_stock_list_in_sector("迅投一级行业板块加权指数")
#### 获取迅投板块指数合约信息
xt_sector_index_info = xtdata.get_instrument_detail(xt_sector_index_list[0])
xt_sector_index = xt_sector_index_list[0]
print(xt_sector_index_info)
#### 订阅合约数据
xtdata.subscribe_quote(xt_sector_index, period='1d', start_time='', end_time='20231026', count=1, callback=None)
#### 下载指定合约历史行情
xtdata.download_history_data(xt_sector_index, '1d', '20231020', '20231026')
#### 获取指定合约历史行情
day_data = xtdata.get_market_data_ex(field_list=[], stock_list=[xt_sector_index], period='1d', start_time='',end_time='20231026',  count=5, dividend_type='none', fill_data=True)
print(day_data)


```

```python
{'ExchangeID': 'BKZS', 'InstrumentID': '260992', 'InstrumentName': 'SW1农林牧渔加权', 'ProductID': '', 'ProductName': '', 'ExchangeCode': '260992', 'UniCode': '260992', 'CreateDate': '0', 'OpenDate': '0', 'ExpireDate': 0, 'PreClose': 26232.32, 'SettlementPrice': 1.7976931348623157e+308, 'UpStopPrice': 1.7976931348623157e+308, 'DownStopPrice': 1.7976931348623157e+308, 'FloatVolume': 1.7976931348623157e+308, 'TotalVolume': 1.7976931348623157e+308, 'LongMarginRatio': 1.7976931348623157e+308, 'ShortMarginRatio': 1.7976931348623157e+308, 'PriceTick': 0.01, 'VolumeMultiple': 1, 'MainContract': 2147483647, 'LastVolume': 2147483647, 'InstrumentStatus': 2147483647, 'IsTrading': False, 'IsRecent': False, 'ProductTradeQuota': None, 'ContractTradeQuota': None, 'ProductOpenInterestQuota': None, 'ContractOpenInterestQuota': None}
{'260992.BKZS':                    time      open      high       low     close    volume  \
20231020  1697731200000  24602.81  24703.36  24401.10  24472.14  11904789   
20231023  1697990400000  24403.87  24668.01  24071.37  24185.03  12184223   
20231024  1698076800000  24197.98  24566.55  24095.19  24539.91  11494663   
20231025  1698163200000  24717.87  25125.34  24717.87  24973.70  12586106   
20231026  1698249600000  24887.32  25203.12  24809.58  25138.33  12035455   

                amount  settelementPrice  openInterest  preClose  suspendFlag  
20231020  1.012435e+10               0.0            15  24683.79            0  
20231023  9.617285e+09               0.0            15  24472.14            0  
20231024  9.028663e+09               0.0            15  24185.03            0  
20231025  1.105085e+10               0.0            15  24539.91            0  
20231026  1.008865e+10               0.0            15  24973.70            0  }

```

###### #获取指数tick数据

获取全推tick数据的函数是用户主动调用的工具。所谓"全推tick数据"，指的是以tick（最小报价单位）为单位的实时市场数据，包括每一笔交易的信息，如成交金额、成交量、收盘价等。通过主动调用这个函数，用户能实时获得最新的市场动态，从而做出及时和准确的投资决策。

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
xtdata.get_full_tick(code_list)


```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| code_list | list | 合约列表 |

返回值

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| timetag | str | 时间 |
| lastPrice | float | 最新价 |
| open | float | 开盘价 |
| low | float | 最低价 |
| amount | float | 成交额 |
| volume | int | 成交总量（单位：手） |
| pvolume | int | 原始成交总量（券商QMT与 volume一致，投研端的单位：股） |
| openInt | int | 持仓量 |
| stockStatus | str | 证券状态 |
| lastClose | float | 前收盘价 |
| lastSettlementPrice | float | 前结算价 |
| settlementPrice | float | 今结算价 |
| askPrice | list | 多档委卖价 |
| bidPrice | list | 多档委买价 |
| askVol | list | 多档委卖量 |
| bidVol | list | 多档委买量 |

```python
#### coding=utf-8
from xtquant import xtdata

#### 获取迅投板块指数代码列表
xt_sector_index_list = xtdata.get_stock_list_in_sector("迅投一级行业板块加权指数")
#### 获取迅投板块指数信息
xt_sector_index_info = xtdata.get_instrument_detail(xt_sector_index_list[0])
#### 获取迅投板块指数tick数据
ret_full_tick = xtdata.get_full_tick([xt_sector_index])
print(ret_full_tick)

```

```python
{'260992.BKZS': {'timetag': '20231114 15:00:09',
  'lastPrice': 26327.94,
  'open': 26190.7,
  'high': 26430.76,
  'low': 26186.34,
  'lastClose': 26232.32,
  'amount': 7523740134,
  'volume': 9392934,
  'pvolume': 9392934,
  'stockStatus': 5,
  'openInt': 15,
  'settlementPrice': 0,
  'lastSettlementPrice': 0,
  'askPrice': [0, 0, 0, 0, 0],
  'bidPrice': [0, 0, 0, 0, 0],
  'askVol': [0, 0, 0, 0, 0],
  'bidVol': [0, 0, 0, 0, 0]}}


```

##### #获取迅投商品市场指数行情数据

提示

1.获取迅投商品市场指数行情数据，如要获取历史数据需要进行下载download_history_data,再根据函数get_market_data_ex获取2.VIP 权限数据在新窗口打开

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
#### 下载合约
xtdata.download_history_data(stock_code,period = "1d")
#### 获取迅投商品市场指数行情数据
xtdata.get_market_data_ex([],[stock_code],period='1d')

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| stock_code | str | 合约列表 |

返回值

```python
#### coding=utf-8
from xtquant import xtdata
xtdata.download_history_data('290000.BKZS',period = "1d")
#### 获取迅投商品市场指数行情数据
xtdata.get_market_data_ex([],['290000.BKZS'],period='1d')

```

```python
{'290000.BKZS':                    time    open    high     low   close    volume  \
 19960102   820512000000  138.55  138.55  138.55  138.55         0   
 19960103   820598400000  137.86  137.86  137.86  137.86         0   
 19960104   820684800000  137.86  137.86  137.86  137.86         0   
 19960105   820771200000  137.90  137.90  137.90  137.90         0   
 19960108   821030400000  137.82  137.82  137.82  137.82         0   
 ...                 ...     ...     ...     ...     ...       ...   
 20231017  1697472000000  240.20  240.23  238.14  238.40  23597871   
 20231018  1697558400000  238.39  239.81  237.67  237.89  24646472   
 20231019  1697644800000  238.02  239.21  237.31  238.64  24785048   
 20231020  1697731200000  238.60  239.34  236.77  237.10  25381186   
 20231023  1697990400000  237.18  237.45  234.96  235.61  27538299   
 
                 amount  settelementPrice  openInterest  preClose  suspendFlag  
 19960102  0.000000e+00               0.0             0    138.69            0  
 19960103  0.000000e+00               0.0             0    138.55            0  
 19960104  0.000000e+00               0.0             0    137.86            0  
 19960105  0.000000e+00               0.0             0    137.86            0  
 19960108  0.000000e+00               0.0             0    137.90            0  
 ...                ...               ...           ...       ...          ...  
 20231017  1.400718e+12               0.0            13    239.99            0  
 20231018  1.499089e+12               0.0            13    238.40            0  
 20231019  1.449394e+12               0.0            13    237.89            0  
 20231020  1.513323e+12               0.0            13    238.64            0  
 20231023  1.549690e+12               0.0            13    237.10            0  
 
 [6742 rows x 11 columns]}

```



---

### #获取期权数据

**来源**: [https://dict.thinktrader.net/dictionary/option.html](https://dict.thinktrader.net/dictionary/option.html)



##### #获取期权数据

###### #获取指定期权标的对应的期权品种列表

为了获取与指定期权标的相关的期权品种列表，你需要使用此函数操作。根据你的需求，这个过程将需要输入期权标的（如某个公司的股票代码）作为参数，接下来，该函数将返回所有与此期权标的相关的期权品种信息。这样的功能使投资者能够对期权市场有更详尽、全面的掌握，从而做出更科学、合理的投资决策。

#### #方式1：内置python

调用方法

```python
#encoding:gbk
def init(ContextInfo):
  pass

def after_init(ContextInfo):
  data=ContextInfo.get_option_undl_data(undl_code_ref)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| undl_code_ref | string | 期权标的代码 |

返回

提示

```python
#encoding:gbk

def init(ContextInfo):
	ContextInfo.etf_code = "510050.SH"
	
def after_init(ContextInfo):
	data=ContextInfo.get_option_undl_data('510300.SH')
	print(data)


```

```python
 ['10005347.SHO', '10005348.SHO', '10005349.SHO', '10005350.SHO', '10005351.SHO', '10005352.SHO', '10005353.SHO', '10005354.SHO', '10005355.SHO', '10005356.SHO', '10005357.SHO', '10005358.SHO', '10005359.SHO', '10005360.SHO', '10005361.SHO', '10005362.SHO', '10005363.SHO', '10005364.SHO', '10005387.SHO', '10005388.SHO', '10005391.SHO', '10005392.SHO', '10005467.SHO', '10005468.SHO', '10005783.SHO', '10005784.SHO', '10005785.SHO', '10005786.SHO', '10005787.SHO', '10005788.SHO', '10005789.SHO', '10005790.SHO', '10005791.SHO', '10005792.SHO', '10005793.SHO', '10005794.SHO', '10005795.SHO', '10005796.SHO', '10005797.SHO', '10005798.SHO', '10005799.SHO', '10005800.SHO', '10005867.SHO', '10005868.SHO', '10005875.SHO', '10005876.SHO', '10005897.SHO', '10005898.SHO', '10005931.SHO', '10005932.SHO', '10005933.SHO', '10005934.SHO', '10005935.SHO', '10005936.SHO', '10005937.SHO', '10005938.SHO', '10005939.SHO', '10005940.SHO', '10005941.SHO', '10005942.SHO', '10005943.SHO', '10005944.SHO', '10005945.SHO', '10005946.SHO', '10005947.SHO', '10005948.SHO', '10006007.SHO', '10006008.SHO', '10006019.SHO', '10006020.SHO', '10006021.SHO', '10006022.SHO', '10006023.SHO', '10006024.SHO', '10006043.SHO', '10006044.SHO', '10006045.SHO', '10006046.SHO', '10006047.SHO', '10006048.SHO', '10006049.SHO', '10006050.SHO', '10006051.SHO', '10006052.SHO', '10006053.SHO', '10006054.SHO', '10006055.SHO', '10006056.SHO', '10006057.SHO', '10006058.SHO', '10006059.SHO', '10006060.SHO', '10006117.SHO', '10006118.SHO', '10006135.SHO', '10006136.SHO', '10006137.SHO', '10006138.SHO', '10006139.SHO', '10006140.SHO', '10006141.SHO', '10006142.SHO']

```

#### #方式2：原生python

调用方法

```python
from xtquant import xtdata
xtdata.get_option_undl_data(undl_code_ref)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| undl_code_ref | string | 期权标的代码 |

返回

提示

```python
from xtquant import xtdata
print(xtdata.get_option_undl_data("510300.SH"))


```

```python
 ['10005347.SHO', '10005348.SHO', '10005349.SHO', '10005350.SHO', '10005351.SHO', '10005352.SHO', '10005353.SHO', '10005354.SHO', '10005355.SHO', '10005356.SHO', '10005357.SHO', '10005358.SHO', '10005359.SHO', '10005360.SHO', '10005361.SHO', '10005362.SHO', '10005363.SHO', '10005364.SHO', '10005387.SHO', '10005388.SHO', '10005391.SHO', '10005392.SHO', '10005467.SHO', '10005468.SHO', '10005783.SHO', '10005784.SHO', '10005785.SHO', '10005786.SHO', '10005787.SHO', '10005788.SHO', '10005789.SHO', '10005790.SHO', '10005791.SHO', '10005792.SHO', '10005793.SHO', '10005794.SHO', '10005795.SHO', '10005796.SHO', '10005797.SHO', '10005798.SHO', '10005799.SHO', '10005800.SHO', '10005867.SHO', '10005868.SHO', '10005875.SHO', '10005876.SHO', '10005897.SHO', '10005898.SHO', '10005931.SHO', '10005932.SHO', '10005933.SHO', '10005934.SHO', '10005935.SHO', '10005936.SHO', '10005937.SHO', '10005938.SHO', '10005939.SHO', '10005940.SHO', '10005941.SHO', '10005942.SHO', '10005943.SHO', '10005944.SHO', '10005945.SHO', '10005946.SHO', '10005947.SHO', '10005948.SHO', '10006007.SHO', '10006008.SHO', '10006019.SHO', '10006020.SHO', '10006021.SHO', '10006022.SHO', '10006023.SHO', '10006024.SHO', '10006043.SHO', '10006044.SHO', '10006045.SHO', '10006046.SHO', '10006047.SHO', '10006048.SHO', '10006049.SHO', '10006050.SHO', '10006051.SHO', '10006052.SHO', '10006053.SHO', '10006054.SHO', '10006055.SHO', '10006056.SHO', '10006057.SHO', '10006058.SHO', '10006059.SHO', '10006060.SHO', '10006117.SHO', '10006118.SHO', '10006135.SHO', '10006136.SHO', '10006137.SHO', '10006138.SHO', '10006139.SHO', '10006140.SHO', '10006141.SHO', '10006142.SHO']

```

###### #获取历史期权列表

函数能帮助用户获取历史期权列表, 包括某日历史在上交所上市的认购合约和认沽合约, 也包括已经退市的合约。通过这一函数, 投资者可以回溯和分析不同类型合约的历史行为, 对市场变化有更全面的理解, 从而制定出更为稳健和有效的投资策略。

#### #方式1：内置python

调用方法

```python
#encoding:gbk
def init(ContextInfo):
  pass

def after_init(ContextInfo):
  ContextInfo.get_option_list(undl_code,dedate,opttype,isavailable)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| undl_cod | str | 期权标的代码 |
| dedate | str | 期权到期月或当前交易日期，"YYYYMM"格式为期权到期月，"YYYYMMDD"格式为获取当前日期交易的期权 |
| opttype | str | 期权类型，默认值为空，"CALL"，"PUT"，为空时认购认沽都取 |
| isavailable | bool | 是否可交易，当dedate的格式为"YYYYMMDD"格式为获取当前日期交易的期权时，isavailable为True时返回当前可用，为False时返回当前和历史可用 |

返回

提示

获取历史期权需要下载过期合约列表

```python
#encoding:gbk

'''获取到期月份为202101的上交所510300ETF认购合约 '''

def init(ContextInfo):
  pass

def after_init(ContextInfo):
  # 获取到期月份为202101的上交所510300ETF认购合约
  data=ContextInfo.get_option_list('510300.SH','202101',"CALL")

  # 获取20210104当天上交所510300ETF可交易的认购合约
  #data=ContextInfo.get_option_list('510300.SH','20210104',"CALL",True)

  #获取20210104当天上交所510300ETF已经上市的认购合约(包括退市)
  #data=ContextInfo.get_option_list('510300.SH','20210104',"CALL",False)

  print(data)


```

```python

['10002931.SHO', '10002932.SHO', '10002933.SHO', '10002934.SHO', '10002935.SHO', '10002936.SHO', '10002937.SHO', '10002938.SHO', '10002939.SHO', '10003031.SHO', '10003093.SHO', '10003117.SHO', '10003125.SHO', '10003126.SHO', '10003127.SHO', '10003128.SHO', '10003129.SHO', '10003130.SHO', '10003131.SHO', '10003132.SHO', '10003133.SHO', '10003197.SHO']


```

#### #方式2：原生python

调用方法

```python
from xtquant import xtdata
xtdata.get_option_list(undl_code,dedate,opttype,isavailable)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| undl_cod | str | 期权标的代码 |
| dedate | str | 期权到期月或当前交易日期，"YYYYMM"格式为期权到期月，"YYYYMMDD"格式为获取当前日期交易的期权 |
| opttype | str | 期权类型，默认值为空，"CALL"，"PUT"，为空时认购认沽都取 |
| isavailable | bool | 是否可交易，当dedate的格式为"YYYYMMDD"格式为获取当前日期交易的期权时，isavailable为True时返回当前可用，为False时返回当前和历史可用 |

返回

提示

获取历史期权需要下载过期合约列表

```python
from xtquant import xtdata

#### 获取到期月份为202101的上交所510300ETF认购合约
data = xtdata.get_option_list('510300.SH','202101',"CALL")

#### 获取20210104当天上交所510300ETF可交易的认购合约
#data=xtdata.get_option_list('510300.SH','20210104',"CALL",True)

#获取20210104当天上交所510300ETF已经上市的认购合约(包括退市)
#data=xtdata.get_option_list('510300.SH','20210104',"CALL",False)

print(data)


```

```python

['10002931.SHO', '10002932.SHO', '10002933.SHO', '10002934.SHO', '10002935.SHO', '10002936.SHO', '10002937.SHO', '10002938.SHO', '10002939.SHO', '10003031.SHO', '10003093.SHO', '10003117.SHO', '10003125.SHO', '10003126.SHO', '10003127.SHO', '10003128.SHO', '10003129.SHO', '10003130.SHO', '10003131.SHO', '10003132.SHO', '10003133.SHO', '10003197.SHO']


```

###### #获取指定期权品种的详细信息

该函数能帮助用户获取指定期权品种的详细信息，如期权代码、市场、涨跌停价、期权行权价以及期权行权终止日等关键数据。通过使用此功能，投资者可以快速获取与特定期权品种有关的各项重要信息，更加清楚地理解该期权的具体状况，从而为投资决策提供准确的参考依据。

#### #方法1：内置python

调用方法

```python
#encoding:gbk
def init(ContextInfo):
  pass

def after_init(ContextInfo):
  ContextInfo.get_option_detail_data(optioncode)


```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| optioncode | str | 期权代码 |

提示

当填写空字符串时候默认为当前主图的期权品种

返回

字典类型

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| ExchangeID | str | 期权市场代码 |
| InstrumentID | str | 期权代码 |
| ProductID | str | 期权标的的产品ID |
| OpenDate | - | 发行日期 |
| ExpireDate | - | 到期日 |
| PreClose | float | 前收价格 |
| SettlementPrice | float | 前结算价格 |
| UpStopPrice | float | 当日涨停价 |
| DownStopPrice | float | 当日跌停价 |
| LongMarginRatio | float | 多头保证金率 |
| ShortMarginRatio | float | 空头保证金率 |
| PriceTick | float | 最小变价单位 |
| VolumeMultiple | int | 合约乘数 |
| MaxMarketOrderVolume | int | 涨跌停价最大下单量 |
| MinMarketOrderVolume | int | 涨跌停价最小下单量 |
| MaxLimitOrderVolume | int | 限价单最大下单量 |
| MinLimitOrderVolume | int | 限价单最小下单量 |
| OptUnit | int | 期权合约单位 |
| MarginUnit | float | 期权单位保证金 |
| OptUndlCode | str | 期权标的证券代码 |
| OptUndlMarket | str | 期权标的证券市场 |
| OptExercisePrice | float | 期权行权价 |
| NeeqExeType | str | 全国股转转让类型 |
| OptUndlRiskFreeRate | float | 期权标的无风险利率 |
| OptUndlHistoryRate | float | 期权标的历史波动率 |
| EndDelivDate | - | 期权行权终止日 |
| optType | str | 期权类型 |

```python
#encoding:gbk
def init(ContextInfo):
  pass

def after_init(ContextInfo):
  print(ContextInfo.get_option_detail_data('10002235.SHO'))

```

```python
{'ExchangeID': 'SHO', 'InstrumentID': '10002235', 'ProductID': '50ETF(510050)', 'OpenDate': 20200123, 'ExpireDate': 20200923, 'PreClose': 0.3199, 'SettlementPrice': 0.322, 'UpStopPrice': 0.6542, 'DownStopPrice': 0.0001, 'LongMarginRatio': 12.0, 'ShortMarginRatio': 7.0, 'PriceTick': 0.0001, 'VolumeMultiple': 10000, 'MaxMarketOrderVolume': 10, 'MinMarketOrderVolume': 1, 'MaxLimitOrderVolume': 50, 'MinLimitOrderVolume': 1, 'OptUnit': 1.7976931348623157e+308, 'MarginUnit': 7206.4, 'OptUndlCode': '510050', 'OptUndlMarket': 'SH', 'OptExercisePrice': 3.0, 'NeeqExeType': 0, 'OptUndlRiskFreeRate': 0.03234, 'OptUndlHistoryRate': 0.283734422522, 'EndDelivDate': 20200923, 'optType': 'CALL'}


```

#### #方法2：原生python

调用方法

```python
from xtquant import xtdata
xtdata.get_option_detail_data(optioncode)


```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| optioncode | str | 期权代码 |

返回

字典类型

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| ExchangeID | str | 期权市场代码 |
| InstrumentID | str | 期权代码 |
| ProductID | str | 期权标的的产品ID |
| OpenDate | - | 发行日期 |
| ExpireDate | - | 到期日 |
| PreClose | float | 前收价格 |
| SettlementPrice | float | 前结算价格 |
| UpStopPrice | float | 当日涨停价 |
| DownStopPrice | float | 当日跌停价 |
| LongMarginRatio | float | 多头保证金率 |
| ShortMarginRatio | float | 空头保证金率 |
| PriceTick | float | 最小变价单位 |
| VolumeMultiple | int | 合约乘数 |
| MaxMarketOrderVolume | int | 涨跌停价最大下单量 |
| MinMarketOrderVolume | int | 涨跌停价最小下单量 |
| MaxLimitOrderVolume | int | 限价单最大下单量 |
| MinLimitOrderVolume | int | 限价单最小下单量 |
| OptUnit | int | 期权合约单位 |
| MarginUnit | float | 期权单位保证金 |
| OptUndlCode | str | 期权标的证券代码 |
| OptUndlMarket | str | 期权标的证券市场 |
| OptExercisePrice | float | 期权行权价 |
| NeeqExeType | str | 全国股转转让类型 |
| OptUndlRiskFreeRate | float | 期权标的无风险利率 |
| OptUndlHistoryRate | float | 期权标的历史波动率 |
| EndDelivDate | - | 期权行权终止日 |
| optType | str | 期权类型 |

```python
from xtquant import xtdata
print(xtdata.get_option_detail_data('10002235.SHO'))

```

```python
{'ExchangeID': 'SHO', 'InstrumentID': '10002235', 'ProductID': '50ETF(510050)', 'OpenDate': 20200123, 'ExpireDate': 20200923, 'PreClose': 0.3199, 'SettlementPrice': 0.322, 'UpStopPrice': 0.6542, 'DownStopPrice': 0.0001, 'LongMarginRatio': 12.0, 'ShortMarginRatio': 7.0, 'PriceTick': 0.0001, 'VolumeMultiple': 10000, 'MaxMarketOrderVolume': 10, 'MinMarketOrderVolume': 1, 'MaxLimitOrderVolume': 50, 'MinLimitOrderVolume': 1, 'OptUnit': 1.7976931348623157e+308, 'MarginUnit': 7206.4, 'OptUndlCode': '510050', 'OptUndlMarket': 'SH', 'OptExercisePrice': 3.0, 'NeeqExeType': 0, 'OptUndlRiskFreeRate': 0.03234, 'OptUndlHistoryRate': 0.283734422522, 'EndDelivDate': 20200923, 'optType': 'CALL'}


```

###### #基于BS模型计算欧式期权理论价格

基于Black-Scholes-Merton模型，输入期权标的价格、期权行权价、无风险利率、期权标的年化波动率、剩余天数、标的分红率、计算期权的理论价格

#### #方法1：内置python

调用方法

```python
#encoding:gbk
def init(ContextInfo):
  pass

def after_init(ContextInfo):
  ContextInfo.bsm_price(optionType,objectPrices,strikePrice,riskFree,sigma,days,dividend)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| optionType | str | 期权类型，认购：'C'，认沽：'P' |
| objectPrices | float | 期权标的价格，可以是价格列表或者单个价格 |
| strikePrice | float | 期权行权价 |
| riskFree | float | 无风险收益率 |
| sigma | float | 标的波动率 |
| days | int | 剩余天数 |
| dividend | float | 分红率 |

返回

提示

```python
#encoding:gbk
import numpy as np


def init(ContextInfo):
  pass

def after_init(ContextInfo):
  object_prices=list(np.arange(3,4,0.01));
  #计算剩余15天的行权价3.5的认购期权,在无风险利率3%,分红率为0,标的年化波动率为23%时标的价格从3元到4元变动过程中期权理论价格序列
  prices=ContextInfo.bsm_price('C',object_prices,3.5,0.03,0.23,15,0)
  print(prices)
  #计算剩余15天的行权价3.5的认购期权,在无风险利率3%,分红率为0,标的年化波动率为23%时标的价格为3.51元的平值期权的理论价格
  price=ContextInfo.bsm_price('C',3.51,3.5,0.03,0.23,15,0)
  print(price)


```

```python
#### 计算剩余15天的行权价3.5的认购期权,在无风险利率3%,分红率为0,标的年化波动率为23%时标的价格从3元到4元变动过程中期权理论价格序列
[0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0001, 0.0002, 0.0002, 0.0002, 0.0003, 0.0004, 0.0005, 0.0006, 0.0007, 0.0008, 0.001, 0.0012, 0.0015, 0.0017, 0.0021, 0.0025, 0.0029, 0.0034, 0.004, 0.0046, 0.0054, 0.0062, 0.0072, 0.0082, 0.0094, 0.0108, 0.0122, 0.0138, 0.0156, 0.0176, 0.0197, 0.022, 0.0246, 0.0273, 0.0302, 0.0334, 0.0368, 0.0404, 0.0443, 0.0484, 0.0527, 0.0573, 0.0621, 0.0672, 0.0725, 0.0781, 0.0839, 0.0899, 0.0962, 0.1027, 0.1094, 0.1163, 0.1235, 0.1308, 0.1383, 0.146, 0.1539, 0.162, 0.1702, 0.1785, 0.1871, 0.1957, 0.2044, 0.2133, 0.2223, 0.2314, 0.2405, 0.2498, 0.2591, 0.2685, 0.278, 0.2875, 0.2971, 0.3067, 0.3164, 0.3261, 0.3359, 0.3456, 0.3554, 0.3653, 0.3751, 0.385, 0.3949, 0.4048, 0.4147, 0.4246, 0.4346, 0.4445, 0.4545, 0.4644, 0.4744, 0.4844, 0.4944]
#### 计算剩余15天的行权价3.5的认购期权,在无风险利率3%,分红率为0,标的年化波动率为23%时标的价格为3.51元的平值期权的理论价格
0.0725


```

###### #基于BS模型计算欧式期权隐含波动率

基于Black-Scholes-Merton模型,输入期权标的价格、期权行权价、期权现价、无风险利率、剩余天数、标的分红率,计算期权的隐含波动率

#### #方法1：内置python

调用方法

```python
#encoding:gbk
def init(ContextInfo):
    pass

def after_init(ContextInfo):
    ContextInfo.bsm_iv(optionType,objectPrices,strikePrice,optionPrice,riskFree,days,dividend)


```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| optionType | str | 期权类型，认购：'C'，认沽：'P' |
| objectPrices | float | 期权标的价格，可以是价格列表或者单个价格 |
| strikePrice | float | 期权行权价 |
| riskFree | float | 无风险收益率 |
| sigma | float | 标的波动率 |
| days | int | 剩余天数 |
| dividend | float | 分红率 |

返回

double

```python
#encoding:gbk
import numpy as np

def init(ContextInfo):
    pass

def after_init(ContextInfo):
    # 计算剩余15天的行权价3.5的认购期权,在无风险利率3%,分红率为0时,标的现价3.51元,期权价格0.0725元时的隐含波动率
    iv=ContextInfo.bsm_iv('C',3.51,3.5,0.0725,0.03,15)
    print(iv)

```

```python
    0.2299

```

##### #期权行情数据

###### #获取期权行情数据

获取期权最新数据，首先需要进行数据订阅。完成合约订阅后，用get_market_data_ex函数即可提取相关信息。这个过程包含两大步骤：第一，通过订阅操作确保能接收到你感兴趣的期权合约的更新；第二，调用get_market_data_ex函数来实际获取并处理这些订阅到的数据,如果需要用到历史数据或过期合约数据，需要使用download_history_data进行下载。这样，使用者就能获得最新和详细的期权数据，有助于做出更精准的投资决策。

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
#### 下载指定合约历史行情
xtdata.download_history_data(stock_code, period, start_time='', end_time='')
#### 订阅指定合约行情
xtdata.subscribe_quote(stock_code, period='', start_time='', end_time='', count=0, callback=None)
#### 等待订阅完成
time.sleep(1)  
#### 获取指定合约行情
xtdata.get_market_data_ex(field_list = [], stock_list = [], period = '', start_time = '', end_time = '', count = -1, dividend_type = 'none', fill_data = True)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| stock_code | str | 股票代码 |
| start_time | str | 开始时间格式YYYYMMDD/YYYYMMDDhhmmss |
| end_time | str | 结束时间 |
| count | int | 数量 -1全部/n: 从结束时间向前数n个 |
| period | str | 周期 分笔"tick" 分钟线"1m"/"5m" 日线"1d" |

| 参数名称 | 类型 | 描述 |
| --- | --- | --- |
| field_list | list | 表示所有字段。不同的数据周期，取值范围有所不同。 |
| stock_list | list | 合约代码列表 |
| period | str | 数据周期，默认是当前主图周期。可选值如下： 'tick' (分笔线)， '1d' (日线)， '1m' (1分钟线)， '5m' (5分钟线)， '15m' (15分钟线)， 'l2quote' (Level2行情快照)， 'l2quoteaux' (Level2行情快照补充)， 'l2order' (Level2逐笔委托)， 'l2transaction' (Level2逐笔成交)，'l2transactioncount' (Level2大单统计)， 'l2orderqueue' (Level2委买委卖队列) |
| start_time | str | 开始时间。为空时默认为最早时间。时间格式为'20201231'或'20201231093000' |
| end_time | str | 结束时间。为空时默认为最新时间。时间格式为'20201231'或'20201231235959' |
| count | int | 数据最大个数。-1表示不做个数限制 |
| dividend_type | str | 复权方式，默认是当前主图复权方式。可选值包括： 'none' (不复权)， 'front'(前复权)， 'back' (后复权)， 'front_ratio' (等比前复权)， 'back_ratio' (等比后复权) |
| fill_data | bool | 停牌填充方式 |

返回值

```python
#### coding=utf-8
from xtquant import xtdata
#### 订阅指定合约最新行情
xtdata.subscribe_quote('10005329.SHO', period='1d', start_time='', end_time='20231026150000', count=1, callback=None)
#### 下载指定合约历史行情
xtdata.download_history_data('10005329.SHO',period = "1d") # ETF期权
xtdata.download_history_data('a2407-C-5200.DF',period = "1d") # 商品期货期权
xtdata.download_history_data('IO2312-C-3550.IF',period = "1d") # 股指期货期权
#### 获取指定合约历史行情
day_data = xtdata.get_market_data_ex([], ['10005329.SHO'], period='1d', start_time='20230101', end_time='20231026', count=-1, dividend_type='front', fill_data=True)
print(day_data)

```

```python
{'10005329.SHO':                    time   open   high    low  close  volume     amount  \
 20231010  1696867200000  2.216  2.248  1.969  1.980     141   290131.0   
 20231011  1696953600000  2.065  2.152  2.000  2.005     389   801904.0   
 20231012  1697040000000  2.255  2.309  2.150  2.210     141   311402.0   
 20231013  1697126400000  2.053  2.075  1.980  2.012     275   560743.0   
 20231016  1697385600000  1.990  1.990  1.753  1.797     539   976868.0   
 20231017  1697472000000  1.818  1.900  1.766  1.866     519   946258.0   
 20231018  1697558400000  1.813  1.881  1.744  1.770     173   309998.0   
 20231019  1697644800000  1.632  1.632  1.244  1.244    1398  1967442.0   
 20231020  1697731200000  1.158  1.264  1.126  1.185    1580  1888661.0   
 20231023  1697990400000  1.230  1.241  0.980  1.057    2397  2597350.0   
 
           settelementPrice  openInterest  preClose  suspendFlag  
 20231010             1.980          3276     2.140            0  
 20231011             2.030          3122     1.980            0  
 20231012             2.210          3083     2.005            0  
 20231013             2.003          2994     2.210            0  
 20231016             1.797          3064     2.012            0  
 20231017             1.859          2969     1.797            0  
 20231018             1.757          2939     1.866            0  
 20231019             1.250          3065     1.770            0  
 20231020             1.185          3582     1.244            0  
 20231023             1.057          4191     1.185            0  }

```

###### #获取过期期权合约代码

注意

获取过期期权合约代码本质上是通过get_stock_list_in_sector()获取到过期板块内容，所以在使用前，请务必确保已经下载过历史合约信息

原生python：调用xtdata.download_history_contracts()进行下载

内置python：在界面端数据管理 - 过期合约数据 - 过期合约列表勾选下载，下载后需要重启客户端生效

#### #内置python

调用方法

```python
C.get_stock_list_in_sector(sector_name)

```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| sector_name | string | 板块名称 |

返回值

示例

```python
#encoding:gbk

import re

def init(C):

  option_code_list1 = get_option_code(C,"IF",data_type = 0) # 获取中金所当前可交易期权合约

  option_code_list2 = get_option_code(C,"SHO",data_type = 1) # 获取上交所已退市可交易期权合约
  option_code_list3 = get_option_code(C,"IF",data_type = 2) # 获取 中金所 所有期权（包含历史）合约

  print(option_code_list1[:5])
  print("="*20)
  print(option_code_list2[:5])
  print("="*20)
  print(option_code_list3[:5])

  # 可通过C.get_option_detail_data()查看合约具体信息

def hanldbar(C):
  return

def get_option_code(C,market,data_type = 0):

    '''

    ToDo:取出指定market的期权合约

    Args:
        market: 目标市场，比如中金所填 IF 

    data_type: 返回数据范围，可返回已退市合约，默认仅返回当前

        0: 仅当前
        1: 仅历史
        2: 历史 + 当前
    
    '''
    _history_sector_dict = {
        "IF":"过期中金所",
        "SF":"过期上期所",
        "DF":"过期大商所",
        "ZF":"过期郑商所",
        "INE":"过期能源中心",
        "SHO":"过期上证期权",
        "SZO":"过期深证期权",
    }

    # _now_secotr_dict = {
    #     "IF":"中金所",
    #     "SF":"上期所",
    #     "DF":"大商所",
    #     "ZF":"郑商所",
    #     "INE":"能源中心",
    #     "SHO":"上证期权",
    #     "SZO":"深证期权",
    # }

    _sector = _history_sector_dict.get(market)
    # _now_sector = _now_secotr_dict.get(market)
    if _sector == None:
        raise KeyError(f"不存在该市场:{market}")
    _now_sector = _sector[2:]
    
    
    # 过期上证和过期深证有专门的板块，不需要处理
    if market == "SHO" or market == "SZO":
        if data_type == 0:
            _list = C.get_stock_list_in_sector(_now_sector)
        elif data_type == 1:
            _list = C.get_stock_list_in_sector(_sector)
        elif data_type == 2:
            _list = C.get_stock_list_in_sector(_sector) + C.get_stock_list_in_sector(_now_sector)
        else:
            raise KeyError(f"data_type参数错误:{data_type}")
        return _list
        
    # 期货期权需要额外处理
    if data_type == 0:
        all_list = C.get_stock_list_in_sector(_now_sector)
    elif data_type == 1:
        all_list = C.get_stock_list_in_sector(_sector)
    elif data_type == 2:
        all_list = C.get_stock_list_in_sector(_sector) + C.get_stock_list_in_sector(_now_sector)
    else:
        raise KeyError(f"data_type参数错误:{data_type}")
    
    _list = []
    pattern1 = r'^[A-Z]{2}\d{4}-[A-Z]-\d{4}\.[A-Z]+$'
    pattern2 = r'^[a-zA-Z]+\d+[a-zA-Z]\d+\.[A-Z]+$'
    pattern3 = r'^[a-zA-Z]+\d+-[a-zA-Z]-\d+\.[A-Z]+$'
    for i in all_list:
        if re.match(pattern1,i):
            _list.append(i)
        elif re.match(pattern2,i):
            _list.append(i)
        elif re.match(pattern3,i):
            _list.append(i)
    # _list =[i for i in all_list if re.match(pattern, i)]
    return _list



```

```python
['HO2312-C-2100.IF', 'HO2312-C-2100.IF', 'HO2312-C-2125.IF', 'HO2312-C-2125.IF', 'HO2312-C-2150.IF']
====================
['10000001.SHO', '10000002.SHO', '10000003.SHO', '10000004.SHO', '10000005.SHO']
====================
['HO2301-C-2325.IF', 'HO2301-C-2325.IF', 'HO2301-C-2350.IF', 'HO2301-C-2350.IF', 'HO2301-C-2375.IF']

```

#### #原生Python

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
xtdata.get_stock_list_in_sector(sector_name)


```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| sector_name | string | 板块名称 |

返回值

示例

```python
from xtquant import xtdata
import re


def get_option_code(market,data_type = 0):

    '''

    ToDo:取出指定market的期权合约

    Args:
        market: 目标市场，比如中金所填 IF 

    data_type: 返回数据范围，可返回已退市合约，默认仅返回当前

        0: 仅当前
        1: 仅历史
        2: 历史 + 当前
    
    '''
    _history_sector_dict = {
        "IF":"过期中金所",
        "SF":"过期上期所",
        "DF":"过期大商所",
        "ZF":"过期郑商所",
        "INE":"过期能源中心",
        "SHO":"过期上证期权",
        "SZO":"过期深证期权",
    }

    # _now_secotr_dict = {
    #     "IF":"中金所",
    #     "SF":"上期所",
    #     "DF":"大商所",
    #     "ZF":"郑商所",
    #     "INE":"能源中心",
    #     "SHO":"上证期权",
    #     "SZO":"深证期权",
    # }

    _sector = _history_sector_dict.get(market)
    # _now_sector = _now_secotr_dict.get(market)
    if _sector == None:
        raise KeyError(f"不存在该市场:{market}")
    _now_sector = _sector[2:]
    
    
    # 过期上证和过期深证有专门的板块，不需要处理
    if market == "SHO" or market == "SZO":
        if data_type == 0:
            _list = xtdata.get_stock_list_in_sector(_now_sector)
        elif data_type == 1:
            _list = xtdata.get_stock_list_in_sector(_sector)
        elif data_type == 2:
            _list = xtdata.get_stock_list_in_sector(_sector) + xtdata.get_stock_list_in_sector(_now_sector)
        else:
            raise KeyError(f"data_type参数错误:{data_type}")
        return _list
        
    # 期货期权需要额外处理
    if data_type == 0:
        all_list = xtdata.get_stock_list_in_sector(_now_sector)
    elif data_type == 1:
        all_list = xtdata.get_stock_list_in_sector(_sector)
    elif data_type == 2:
        all_list = xtdata.get_stock_list_in_sector(_sector) + xtdata.get_stock_list_in_sector(_now_sector)
    else:
        raise KeyError(f"data_type参数错误:{data_type}")
    
    _list = []
    pattern1 = r'^[A-Z]{2}\d{4}-[A-Z]-\d{4}\.[A-Z]+$'
    pattern2 = r'^[a-zA-Z]+\d+[a-zA-Z]\d+\.[A-Z]+$'
    pattern3 = r'^[a-zA-Z]+\d+-[a-zA-Z]-\d+\.[A-Z]+$'
    for i in all_list:
        if re.match(pattern1,i):
            _list.append(i)
        elif re.match(pattern2,i):
            _list.append(i)
        elif re.match(pattern3,i):
            _list.append(i)
    # _list =[i for i in all_list if re.match(pattern, i)]
    return _list


if __name__ == "__main__":
  xtdata.download_history_contracts() # 下载历史合约信息

  option_code_list1 = get_option_code("IF",data_type = 0) # 获取中金所当前可交易期权合约

  option_code_list2 = get_option_code("SHO",data_type = 1) # 获取上交所已退市可交易期权合约
  option_code_list3 = get_option_code("IF",data_type = 2) # 获取 中金所 所有期权（包含历史）合约

  print(option_code_list1[:5])
  print("="*20)
  print(option_code_list2[:5])
  print("="*20)
  print(option_code_list3[:5])

  # 可通过xtdata.get_option_detail_data()查看合约具体信息



```

```python
['HO2312-C-2100.IF', 'HO2312-C-2100.IF', 'HO2312-C-2125.IF', 'HO2312-C-2125.IF', 'HO2312-C-2150.IF']
====================
['10000001.SHO', '10000002.SHO', '10000003.SHO', '10000004.SHO', '10000005.SHO']
====================
['HO2301-C-2325.IF', 'HO2301-C-2325.IF', 'HO2301-C-2350.IF', 'HO2301-C-2350.IF', 'HO2301-C-2375.IF']

```

###### #获取期权全推数据

获取全推tick数据的函数是用户主动调用的工具。所谓"全推tick数据"，指的是以tick（最小报价单位）为单位的实时市场数据，包括每一笔交易的信息，如成交金额、成交量、收盘价等。通过主动调用这个函数，用户能实时获得最新的市场动态，从而做出及时和准确的投资决策。

调用方法

```python
#### coding=utf-8
from xtquant import xtdata
xtdata.get_full_tick(code_list)


```

参数

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| code_list | list | 合约列表 |

返回值

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| timetag | str | 时间 |
| lastPrice | float | 最新价 |
| open | float | 开盘价 |
| low | float | 最低价 |
| amount | float | 成交额 |
| volume | int | 成交总量（单位：手） |
| pvolume | int | 原始成交总量（券商QMT与 volume一致，投研端的单位：股） |
| openInt | int | 持仓量 |
| stockStatus | str | 证券状态 |
| lastClose | float | 前收盘价 |
| lastSettlementPrice | float | 前结算价 |
| settlementPrice | float | 今结算价 |
| askPrice | list | 多档委卖价 |
| bidPrice | list | 多档委买价 |
| askVol | list | 多档委卖量 |
| bidVol | list | 多档委买量 |

```python
#### coding=utf-8
from xtquant import xtdata
ret_full_tick = xtdata.get_full_tick(['10005331.SHO'])
print(ret_full_tick)

```

```python
{'10005331.SHO': {'timetag': '20231026 10:32:56.950', 'lastPrice': 0.05470000000000001, 'open': 0.0551, 'high': 0.06100000000000001, 'low': 0.0532, 'lastClose': 0.0568, 'amount': 2018934.84, 'volume': 3524, 'pvolume': 3524, 'stockStatus': 3, 'openInt': 16495, 'settlementPrice': 0, 'lastSettlementPrice': 0, 'askPrice': [0.0548, 0.0549, 0.055, 0.0551, 0.05520000000000001], 'bidPrice': [0.05470000000000001, 0.0546, 0.0545, 0.0544, 0.0543], 'askVol': [25, 20, 65, 33, 30], 'bidVol': [43, 20, 20, 23, 40]}}


```

###### #期权VIX指数

VIX指数编制规则

其中：

σ：VIX/100即VIX=σ*100

T：到期时间

F：指数期权价格对应的远期指数水平

K0：低于F的第一个行权价

Ki：第i个虚值期权的行权价格；如果Ki > K0为看涨期权；如果Ki < K0为看跌期权；如果Ki=K0都选

∆Ki：行权价价格————Ki附近行权价差的一半(注：Ki为最低行权价时∆Ki是最低行权价和下一根行权价的差，类似的，∆Ki为最高行权价时，∆Ki是最好行权价和上一个行权价的差)

R：至到期日的无风险利率

Q(Ki)：行权价为Ki的每个期权的bid-ask价差的中点

VIX指数合约代码规则

#### #沪深VIX指数

| 名称 | VIX指数合约代码 |
| --- | --- |
| 深圳100ETFVIX | 159901VIX.SZO.VIX |
| 创业板ETFVIX | 159915VIX.SZO.VIX |
| 沪深300ETFVIX | 159919VIX.SZO.VIX |
| 中证500ETFVIX | 159922VIX.SZO.VIX |
| 50ETFVIX | 510050VIX.SHO.VIX |
| 300ETFVIX | 510300VIX.SHO.VIX |
| 500ETFVIX | 510500VIX.SHO.VIX |
| 科创50VIX | 588000VIX.SHO.VIX |
| 科创板50VIX | 588080VIX.SHO.VIX |

获取VIX指数行情



---

## 其他与常见问题

### #概述

**来源**: [https://dict.thinktrader.net/VBA/start_now.html](https://dict.thinktrader.net/VBA/start_now.html)



##### #概述

本教程主要介绍量化交易版的公式编写系统，重点介绍模公式系统的编写规则、序列模式和逐 K 线模式下的运行原理及特点。本篇教程的读者需要有一定的 vb 语言编写经验。

##### #详述

###### #1 模型的编写规则

在系统面板左侧模型树中右键,可对模型策略进行新建,编辑和导入等操作。

选新建模型,出现下图模型编辑器主界面。

通过该界面我们可以了解系统的公式设定的内容和相关规则:

每一个指标公式必须有一个名称，这个名称由中文、字母和数字组成，公式名称在 同类公式中必须是唯一的；公式描述是一段文字，用来简单描述该公式的含义，在公式列表时显 示这段文字，这段文字不宜过长；同时该界面也定义了该指标显示的位置，是在主图上与K 线叠 加还是显示在副图上，一般来讲，只有少数几个主图指标会设定为主图叠加，例如MA均线、 BOLL线等。

参数：计算参数用来替代公式中所需要的常数，在使用时可以方便地调节参数，不 必修改公式就可以对计算方法进行调节。参数包括参数参数名、最小值、最大值、缺省值、步 长五个部分，参数名称用于标识参数，计算公式时采用缺省值计算，而最小值和最大值是参数的 调整范围。

其他：包括加密、快速计算、刷新间隔等内容。模型终端支持公式加密功能和凭密 码导出公式功能，如果您不想让别人看到您的公式内容，可以通过此功能对公式进行加密。

用法注释：模型注释是一段文字，相对于模型描述而言它可以很长，主要用来模型 一个公式如何使用、注意事项、计算方法等等。

交易参数：主要用于在交易中，单股模型通过接口单直接下单的交易参数设置。 所有的公式系统都是遵守统一的运算法则，统一的格式进行函数之间的计算，所以我们掌 握了技术指标公式的基本原理，其他的公式也不会出脱其外。 例如我们在指标公式系统内写下公式：

```python
A：=X+Y； B：=A/Z； C：=B*0.618；

```

分析以上公式,我们可以引出一下相关的格式和法则的结论:

#### #1.1 数据的引用

数据来源

公式中的基本数据来源于接收的每日行情数据，这些数据有行情函数从数据库中按照一定 的方式提取，例如，高开低收，成交量，成交额等等。

数据类型

按照公式使用的数据类型，系统可以处理的数据分为两类：变量和常量。

所谓变量就是一个随着时间变化而变化的数据，例如成交量；常量就是一个永远不变的数 据。例如3，每个函数需要的参数可能是变量也可能是常量，不能随便乱用，函数计算的结果一 般是一个变量。

例如计算收盘价均线MA(CLOSE,5)，MA函数要求第一个参数为变量，而CLOSE函数返回的正 是一个变量；MA函数要求的第二个参数是常量，5就是一个常量，所以我们就不能这样书写：MA(5,CLOSE)。

#### #1.2 特殊数据引用

指标数据引用

经常地编制公式的过程当中，需要使用另外一个指标的值，如果按照通常的做法，重新编 写过这个指标显得很麻烦，因此有必要学习使用如何调用别的指标公式。

基本格式为：“指标.指标线”（参数）

a. 指标和指标线之间用顿号分开，一个指标不一定只有一条指标线，所以有必要在指标 后标注指标线的名称，但是如果缺失则表示引用最后一条指标线。

b. 参数在表达式的末尾，必须用括号括起来，参数之间用逗号分开，通过参数设置可以 选择设定该指标的参数，如果参数缺失则表示使用该指标的默认参数设置。

c. 整个表达式用引号引在其中，除参数以外。

例如

“MACD.DEF”（26,12,9）：表示计算MACD指标的DEA指标线，计算参数为26、12、9;

“MACD”（26,12,9）：表示该指标的最后一条指标线，计算参数是26、12、9;

“MACD”：表示该指标的最后一条指标线并且使用公式的默认参数。

跨周期引用指标数据

在量化交易版块决策交易系统当中允许使用不同分析周期上的指标数据，并且支持与自身长短不同的任意周期引用。

a. 基本格式为：“指标.指标线#周期” （参数），格式上只是比上面指标引用多了一个周期设定，其他内容和方法一样，在周期调用上存在以下对应关系：

MIN1：1分钟 MIN5：5分钟......DAY：日线 WEEK：周线 MONTH：月线 YEAR：年线

如上所示，MIN1表示的分析周期为1分钟，其它依次类推。例如：当前周期为日线，那么在公式中使用“MACD.DEA#WEEK”(26,12,9)表示使用了当天所在的本周的MACD指标中的数据。

b. 以上格式的扩展格式为：“指标.指标线##周期”（参数），该格式比基本格式采用了不同的对齐方式，简而言之，就是说“#”的格式调用的本周期所在的上一级周期的指标数据， 那么“##”的格式则表示调用了前一种格式的前一周期的指标数据，举上例而言， “MACD.DEF##WEEK”（26,12,9）表示的是从当天看来的上一周的数据，而基本格式就是当天看来的本周的数据。

注意

在用户翻看一个品种时迅投投研平台是可以自动补数据的，但是无法自动补被引用品种的或者该品种不同周期的数据，在首次使用迅投投研平台或者在不确定被引用数据是否齐全时，请手工进行数据补充工作，手工补充数据方法在《迅投量化投研平台使用说明》中第二章数据管理中有详细说明，此处不再做过多解释。

此处,为了让您能更好的理解关于跨周期引用指标数据，我们添加了一个关于跨周期引用指标基本格式以及如何使用“##”来引用其他指标周期问题的示例。

跨周期引用指标基本格式----"指标.指标线#周期"(参数)；

跨周期引用指标扩展格式----"指标.指标线##周期"(参数)；

例 1.1 :

第一步: 新建一个指标,命名为H, 在H中写入下面这行代码

```python
H1:high;
L1:low;

```

第二步: 新建第二个指标,命名为TEST, 在TEST中写入下面的代码:

```python
preDayHigh: "H.H1##day";   //昨日最高价 
preDayLOW: "H.L1##day";    //昨日最低价

```

第三步: 将指标TEST运行应用于盘面,您将在K线图上看到该品种昨日最高价和昨日最低价。

提示

模型编辑器中还提供了STKINDI函数----引用任意品种任意周期的任意指标输出，具体请参考模型编辑器自带的函数列表里的函数说明。

其他数据引用

使用以下的格式可以在当前的分析界面下引用大盘的数据或者其他个股的数据实现横向上的对比。

引用个股数据引用个股数据时使用下列格式："品种代码$数据"，在以上格式当中调用 CLOSE，VOL，AMOUNT等等！例如"SZ000002$VOL"表示000002该股本周期的成交量， "SH000001$CLOSE"同样也可以表示为大盘本周期的收盘价，此时的大盘被视为一只个股。

模型编辑器还提供了CALLSTOCK函数—可引用其他证券或合约的部分基础数据，具体请参考模型编辑器自带的函数列表里的函数说明。



---

### #聚宽用户引导文档

**来源**: [https://dict.thinktrader.net/strategy/JoinQuant2QMT.html](https://dict.thinktrader.net/strategy/JoinQuant2QMT.html)



#### #聚宽用户引导文档

##### #1. 结构对比

###### #聚宽代码结构

```python
def initialize(context):
    # 定义一个全局变量, 保存要操作的股票，如000001平安银行
    g.security = '000001.XSHE'
    # 运行函数
    run_daily(market_open, time='every_bar')
#### 每个单位时间(如果按天回测,则每天调用一次,如果按分钟,则每分钟调用一次)调用一次
def market_open(context):
    if g.security not in context.portfolio.positions:
        order(g.security, 1000)
    else:
        order(g.security, -800)

```

###### #QMT代码结构

```python
#示例说明：本策略，在回测的每个周期买入主图标的
def init(C):
	#init handlebar函数的入参是ContextInfo对象 可以缩写为C
	#设置测试标的为主图品种
	C.stock= C.stockcode + '.' +C.market
	#accountid为测试的ID 回测模式资金账号可以填任意字符串
	C.accountid = "testS"
def handlebar(C):
    # handlebar在回测时，会在回测周期的每根bar被执行一次
    # handlebar在实时行情下，会随着主图tick的更新被调用

    # passorder是QMT的综合下单函数，具体参数字段参考官方文档
    passorder(23, 1101,C.accountid, C.stock, 5, -1, 1, C)

```

QMT中，所有数据都存储在本地，所有的策略计算都在电脑本地运行，您可以自由使用下载到的数据与python库

##### #2.聚宽代码移植QMT示例

###### #聚宽代码

当价格高于5日均线平均价格1.05时买入，当价格低于5日平均价格0.95时卖出。

```python
#### 导入函数库
import jqdata

#### 初始化函数，设定要操作的股票、基准等等
def initialize(context):
    # 定义一个全局变量, 保存要操作的股票
    # 000001(股票:平安银行)
    g.security = '000001.XSHE'
    # 设定沪深300作为基准
    set_benchmark('000300.XSHG')
    # 开启动态复权模式(真实价格)
    set_option('use_real_price', True)

#### 每个单位时间(如果按天回测,则每天调用一次,如果按分钟,则每分钟调用一次)调用一次
def handle_data(context, data):
    security = g.security
    # 获取股票的收盘价
    close_data = attribute_history(security, 5, '1d', ['close'])
    # 取得过去五天的平均价格
    MA5 = close_data['close'].mean()
    # 取得上一时间点价格
    current_price = close_data['close'][-1]
    # 取得当前的现金
    cash = context.portfolio.cash

    # 如果上一时间点价格高出五天平均价5%, 则全仓买入
    if current_price > 1.05*MA5:
        # 用所有 cash 买入股票
        order_value(security, cash)
        # 记录这次买入
        log.info("Buying %s" % (security))
    # 如果上一时间点价格低于五天平均价, 则空仓卖出
    elif current_price < 0.95*MA5 and context.portfolio.positions[security].closeable_amount > 0:
        # 卖出所有股票,使这只股票的最终持有量为0
        order_target(security, 0)
        # 记录这次卖出
        log.info("Selling %s" % (security))
    # 画出上一时间点价格
    record(stock_price=current_price)


```

###### #QMT代码

单股示例，当价格高于5日均线平均价格1.05时买入，当价格低于5日平均价格0.95时卖出。

```python
#### QMT是一个本地端界面化软件，回测基准，回测手续费，回测起止时间都可在界面右侧栏进行设置


#### 初始化函数，设定要操作的股票，参数等
def init(C):
    # 定义一个全局变量，设定要操作的股票
    # C.stock_list = C.get_stock_list_in_sector("沪深300")  # 获取沪深300股票列表
    C.stock_list = ["000001.SZ"] 
    # 设定回测初始资金
    C.capital = 1000000
    # 设定回测账号，实盘中账号在交易设置截面选择
    C.account_id = "testaccID"
    # # 关于回测时间，既可以在编辑器右侧栏设置，也可通过代码设置
    C.start = '2017-06-06 00:00:00'
    C.end = '2020-06-06 10:00:00'

def handlebar(C):
    #当前k线日期
    bar_date = timetag_to_datetime(C.get_bar_timetag(C.barpos), '%Y%m%d%H%M%S')
    # 获取市场行情，具体参数释义见文档
    market_data = C.get_market_data_ex(["open", "high", "low", "close"],C.stock_list,period = "1d",end_time = bar_date)

    # 获取当前账户资金
    for i in get_trade_detail_data(C.account_id,"stock","account"):
        cash = i.m_dAvailable

    # 获取当前持仓信息，本示例中的holding_dict结构是{stock_code:lots}
    holding_dict = {obj.m_strInstrumentID+"."+obj.m_strExchangeID : obj.m_nVolume for obj in get_trade_detail_data(C.account_id,"stock","position")}
    
    # 遍历gmd返回的字典数据
    for i in market_data:
        # 获取K线数据
        kline = market_data[i]
        # 获取收盘价序列
        close_data = kline["close"]
        # 计算MA5
        MA5 = close_data.rolling(5).mean()
        # 如果上一时间点价格高出五天平均价5%, 且当前无持仓, 则全仓买入
        if close_data.iloc[-1] > 1.05 * MA5.iloc[-1] and i not in holding_dict.keys():
            # 全仓买入，交易记录会被客户端自动记录在回测结果，此处展示按金额交易的方法
            passorder(23, 1123, C.account_id, i, 5, -1, 1, C)
            print(f"{bar_date}——{i}触发买入")
        elif close_data.iloc[-1] < 0.95 * MA5.iloc[-1] and i in holding_dict.keys():
            # 获取当前持仓数量
            lots = holding_dict[i]
            # 全仓卖出，交易记录会被客户端自动记录在回测结果，此处展示按股数交易的方法
            passorder(24, 1101, C.account_id, i, 5, -1, lots, C)
            print(f"{bar_date}——{i}触发卖出")
        

```

##### #3. QMT特色函数

###### #获取数据

get_weight_in_index 获取某只股票在某指数中的绝对权重

get_divid_factors 获取除权除息日和复权因子

get_top10_share_holder 获取十大股东数据

get_etf_info 根据ETF基金代码获取ETF申赎清单及对应成分股数据

get_etf_iopv 根据ETF基金代码获取ETF的基金份额参考净值

subscribe_whole_quote 订阅市场全推(tick)

subscribe_quote 订阅单股行情数据

get_option_list 获取指定日期期权列表



---

### #Token 使用相关

**来源**: [https://dict.thinktrader.net/dictionary/question_answer.html](https://dict.thinktrader.net/dictionary/question_answer.html)



##### #Token 使用相关

###### #无法连接 xtquant 服务

描述：

Exception: 无法连接xtquant服务，请检查QMT-投研版或QMT-极简版是否开启

提示

您未成功启动数据服务或请检查端口是否正确填写port=XXXXX。

###### #Token 失效后是否再次订阅

描述：

如果token刷新失效后，换成新的token，是否需要再次进行订阅操作？

提示

需要让xtdatacenter调整token后重新连接行情，这个可以直接重启xtdatacenter的进程，这会导致下游的xtdata连接断开，断开后重连上需要重新订阅

##### #获取行情相关

###### #k 线数据缺失

描述：

获取到的数据 1m 的 K 线数据缺失。

提示

如果是get_market_data_ex获取K线可以用fill_data=True来填充。

这个填充现在只对 k 线这种标准的数据做了，其他的特色数据没有处理填充的操作。

因此其他函数如果在获取k线数据的时候，如果存在数据缺失，用fill_data=True来填充，并不适用。

###### #订阅数据相关

描述：

盘中订阅完行情全推后，切换行情站点需要重新订阅吗？

提示

###### #数据更新时间相关

描述：

收盘后什么时候能够下载到完整的当日行情数据

提示

股票收盘有两个时间点

大部分股票是 15:00，在交易所撮合尾盘竞价成交后下发行情，一般会延后几秒，大约是15:00:03左右

创业板、科创板有盘后定价交易，如果需要获取这部分数据的话，在15:30收盘之后获取，不需要的话也在15:00获取

期货一般在15:00收盘后有最新的收盘价，在16:30左右有结算价



---

### #场景化示例

**来源**: [https://dict.thinktrader.net/dictionary/scenario_based_example.html](https://dict.thinktrader.net/dictionary/scenario_based_example.html)



##### #场景化示例

###### #判断市场状态，获取市场最新分钟K线

```python
import pandas as pd
from xtquant import xtdata

market = 'SH'

#### 获取市场的品种列表
sl = xtdata.get_stock_list_in_sector(market)

def on_data(datas):
    # 获取当前市场时间
    # 根据推送的数据统计最新的tick时间作为当前市场时间
    market_time = max([datas[i]["time"] for i in datas])

    # 判断是否到达57秒，认为这时的分钟K线已经结束
    if market_time % 60 >= 57:
        print('reach 57 seconds, market_time:' + str(market_time))

        # 获取这个时刻的分钟K线数据
        data = xtdata.get_full_kline([], sl, '1m')
        print(data)
    return


#### 订阅全推数据
xtdata.subscribe_whole_quote([market], callback = on_data)

#### 保持程序运行
xtdata.run()

```

###### #盘前数据准备

```python
from xtquant import xtdata
from datetime import datetime,timedelta
import time
from tqdm import tqdm

##### 交易日切换判断

def trading_date_is_change(market_list = ['SH', 'SZ']) -> bool: 
    """判断交易日是否切换，当全部交易市场都完成交易日切换后，返回True

    Args:
        market_list (list, optional): 交易市场，市场分类参考 https://dict.thinktrader.net/innerApi/variable_convention.html?id=7zqjlm
    Return:
        bool
    """

    market_list = ['SH', 'SZ', 'BJ']
    ls = [0,0,0]
    now_date = datetime.now().date()
    for i in range(len(market_list)):
        market = market_list[i]
        trading_dates = xtdata.get_trading_dates(market)
        if trading_dates:
            if datetime.fromtimestamp(trading_dates[-1] / 1000).date() == now_date:
                print(f'trading date switch success, market: {market}, trading date: {now_date}')
                ls[i] = 1
            else:
                print(f"{market} -- 交易日未切换")

    if all(ls):
        return True
    else:
        return False
            
def update_sector_data() -> None:
    """更新静态数据，包含板块数据
    静态数据是指在当天交易日内不会变化，或基本不会变化的数据（如合约信息可能会盘中少量更新，可忽略）
        交易日列表 合约列表（合约信息）    <- 当日自动更新
        复权数据    <- 当日自动更新
        板块列表、板块成分   <- 需要每天执行下载
    """
    
    xtdata.download_sector_data() # 下载当日板块数据
    【已废弃】xtdata.download_index_weight() # 更新指数权重数据
    xtdata.download_history_contracts() # 下载过期合约数据，包含退市标的信息
    

def update_kline_data(sector_name:str ,period_list:list, start_time:str = "", end_time:str = "", incrementally:bool = True) -> None:
    """xtquant历史数据都是以压缩形式存储在本地的，get_market_data函数与get_market_data_ex函数将会自动拼接本地历史行情与服务器实时行情

    Args:
        sector_name (str): 板块名称，如"沪深A股"
        period_list (list): 支持的周期参考 https://dict.thinktrader.net/innerApi/data_function.html?id=7zqjlm#download-history-data
        start_time (str): 开始时间
            格式为 YYYYMMDD 或 YYYYMMDDhhmmss 或 ''
            例如：'20230101' '20231231235959'
            空字符串代表全部，自动扩展到完整范围
        end_time (str): 结束时间 格式同开始时间
        incrementally (bool): 是否增量下载

    Raises:
        KeyError: _description_
    """
    ls = xtdata.get_stock_list_in_sector(sector_name)
    if len(ls) == 0:
        raise KeyError("股票列表长度为0,板块可能不存在，或数据未更新")
    for period in period_list:
        for stock in tqdm(ls,f"{period} 数据"):
            xtdata.download_history_data(stock,period,start_time,end_time,incrementally)
    
    
def update_financial_data(sector_name:str) -> None:
    """
    Args:
        sector_name (str): 板块名称，如"沪深A股"
    """
    ls = xtdata.get_stock_list_in_sector(sector_name)
    for stock in tqdm(ls,f"更新财务数据"):
        xtdata.download_financial_data(stock)
    
    
def is_trade_time(trading_time_info) -> bool:
    '''
    Args:
        trading_time_info:格式需要如下
            stock : (["09:30:00","11:30:00"],["13:00:00","15:00:00"])
            future : (["09:00:00","10:15:00"],["10:30:00","11:30:00"],["13:30:00","15:00:00"],["21:00:00","26:30:00"])
    return:bool
    '''
    
    _now = int((datetime.datetime.now() - datetime.timedelta(hours=4)).strftime("%H%M%S"))
    for _time_list_ in trading_time_info:
        st_str = _time_list_[0]
        _sp_st = (int(st_str.split(":")[0]) - 4) * 10000 + (int(st_str.replace(":", "")) % 10000)
        et_str = _time_list_[1]
        _sp_et = (int(et_str.split(":")[0]) - 4) * 10000 + (int(et_str.replace(":", "")) % 10000)
        
        if _sp_st <= _now < _sp_et:
            return True
    return False

def trade_logic():
    """具体策略逻辑，写法参考 https://dict.thinktrader.net/nativeApi/code_examples.html?id=7zqjlm#%E4%BA%A4%E6%98%93%E7%A4%BA%E4%BE%8B
    """
    pass

if __name__ == "__main__":
    while not trading_date_is_change(["SH","SZ"]):
        print("休眠60s")
        time.sleep(60)
    # 更新板块信息
    update_sector_data()
    # 更新财务数据
    update_financial_data("沪深A股")
    # 更新历史K线数据
    # 当前交易日的数据来自服务器，历史交易日的数据来自本地
    # 实时K线数据需要通过subscribe_quote订阅,get_market_data_ex函数将会自动拼接本地历史行情与服务器实时行情
    update_kline_data("沪深A股",["1d"],"","",True)
    
    
    ## 非交易时间过滤
    while not is_trade_time((["09:30:00","11:30:00"],["13:00:00","15:00:00"])):
        print("非交易时间")
        time.sleep(3)
    
    while 1:
        # 固定3s判断一次交易逻辑
        trade_logic()
        time.sleep(3)
            

```



---

### #概述

**来源**: [https://dict.thinktrader.net/dictionary/](https://dict.thinktrader.net/dictionary/)



##### #概述

欢迎使用迅投数据服务！本数据字典为您在使用过程中提供相关指导，您可以通过搜索相关数据，找到对应的描述、用法、参数、返回、示例。

如果您是 QMT 基础行情用户，遇到相关问题的时候，请查阅VIP 行情用户优势对比，找到对应问题描述，如没有对应内容，可联系客服反馈。

如果您想成为 VIP 行情用户，请查阅VIP 行情用户-购买流程，进行购买。

如果您已经是 VIP 行情用户，请查阅VIP 行情用户-使用流程，学习使用。

其他问题，欢迎您联系客服反馈。

##### #VIP 行情用户优势对比

###### #通用功能对比

| 数据类型 | 券商版权限 | 基础版权限 | 投研版权限 |
| --- | --- | --- | --- |
| 仿真交易权限 | 不支持 | 支持所有品种：股票、期货、期权 | 支持所有品种：股票、期货、期权 |
| Python交易权限 | 支持 | 支持 | 支持 |
| 图表交易权限 | 不支持 | 不支持 | 支持 |
| 直连期货交易 | 不支持 | 不支持 | 支持 |
| 高级 VBA、Python 函数 | 不支持 | 不支持 | 支持 |
| 专属微信组工程师指导 | 不支持 | 不支持 | 支持 |
|  |  |  | VIP行情权限 |
| 行情数量 | 100 个限制 | 100 个限制 | 300个限制 |
| 盘口档位 | 最高 1 档 | 仅最新价 | 最高 5 档 |
| 品种 | 只支持股票 | 只支持股票 | 支持所有品种：股票、期货 |
| 下载数据-历史范围 | 5m-1年1m-1年tick-1个月 | 5m-1年1m-1年tick-1个月 | 5m-3年1m-3年tick-1年 |
| 下载数据-流速 | 限制 | 限制 | 无限制 |
| 期权 | 不支持 | 不支持 | 需购买开通权限 |
| 因子数据 | 不支持 | 不支持 | 需购买开通权限 |
| 北向、资金流、沪港通数据在新窗口打开 | 不支持 | 不支持 | 支持 |
| 行业、商品指数行情数据在新窗口打开 | 不支持 | 不支持 | 支持 |
| 现货、仓单、席位数据在新窗口打开 | 不支持 | 不支持 | 支持 |
| 可转债数据在新窗口打开 | 不支持 | 不支持 | 支持 |
| ETF申赎清单数据在新窗口打开 | 不支持 | 不支持 | 需购买开通权限 |

###### #行情站点对比

普通行情使用的行情站点与VIP行情也有区别，更换VIP行情站点，能够带来更好的行情体验，添加方式如下：

#### #VIP行情站点

| 地点 | 网址 | 端口 |
| --- | --- | --- |
| VIP迅投绍兴电信 | vipsxmd1.thinktrader.net | 55310 |
| VIP迅投绍兴电信 | vipsxmd2.thinktrader.net | 55310 |
| VIP迅投郑州联通 | ltzzmd2.thinktrader.net | 55300 |
| VIP迅投郑州联通 | ltzzmd1.thinktrader.net | 55300 |
| VIP迅投郑州电信 | dxzzmd1.thinktrader.net | 55300 |
| VIP迅投郑州电信 | dxzzmd2.thinktrader.net | 55300 |

| 地点 | IP地址 | 端口 |
| --- | --- | --- |
| VIP迅投绍兴电信 | 115.231.218.73 | 55310 |
| VIP迅投绍兴电信 | 115.231.218.79 | 55310 |
| VIP迅投郑州联通 | 42.228.16.211 | 55300 |
| VIP迅投郑州联通 | 42.228.16.210 | 55300 |
| VIP迅投郑州电信 | 36.99.48.20 | 55300 |
| VIP迅投郑州电信 | 36.99.48.21 | 55300 |

#### #普通行情站点

| 地点 | 网址 | 端口 |
| --- | --- | --- |
| 迅投浦东电信 | shmd1.thinktrader.net | 55300 |
| 迅投浦东电信 | shmd2.thinktrader.net | 55300 |
| 迅投东莞电信 | szmd1.thinktrader.net | 55300 |
| 迅投东莞电信 | szmd2.thinktrader.net | 55300 |

| 地点 | IP地址 | 端口 |
| --- | --- | --- |
| 迅投浦东电信 | 43.242.96.162 | 55300 |
| 迅投浦东电信 | 43.242.96.164 | 55300 |
| 迅投东莞电信 | 218.16.123.121 | 55300 |
| 迅投东莞电信 | 218.16.123.122 | 55300 |

##### #如何成为 VIP 行情用户

###### #购买流程

#### #步骤一：注册登录

在迅投研官网在新窗口打开使用手机号注册你的投研账号。

提示

记录好你的密码，后续会很重要

#### #步骤二：购买权限

登录你的投研账号，访问投研服务页面在新窗口打开，选择行情用户 VIP，并支付。

支付方式支持微信支付、支付宝以及对公转账，其中对公转账信息如下：

#### #步骤三：查看权限

支付成功后，你就可以在个人中心在新窗口打开看到您的服务已经开启相应时长的使用权限

###### #使用流程

#### #1.如何在券商 QMT 中使用

提示

操作演示

#### #2.如何使用 Token

##### #下载指定 xtquant 包

提示

请提前下载指定 xtquant 包，

Windows:下载链接在新窗口打开或在cmd窗口中运行指令

```python
pip install xtquant -i https://pypi.tuna.tsinghua.edu.cn/simple

```

##### #基础用法 - 获取数据

```python
#### 导入 xtdatacenter 模块
from xtquant import xtdatacenter as xtdc  
  
'''  
设置用于登录行情服务的token，此接口应该先于 init_quote 调用

token可以从投研用户中心获取
https://xuntou.net/#/userInfo
'''  
xtdc.set_token('这里输入token')
  
'''  
设置数据存储根目录，此接口应该先于 init_quote 调用  
datacenter 启动后，会在 data_home_dir 目录下建立若干目录存储数据  
此接口不是必须调用，如果不设置，会使用默认路径
'''  
#### xtdc.set_data_home_dir('data') 

'''
函数用法可通过以下方式查看：
'''
#### print(help(xtdc.set_data_home_dir))  
  
'''  
初始化行情模块  
'''  
xtdc.init()

'''
初始化需要一定时间，完成后即可按照数据字典的对应引导使用
'''

#### 导入 xtdata
from xtquant import xtdata  

#### 获取交易日期
tdl = xtdata.get_trading_dates('SH')  
print(tdl[-10:])  

#### 获取板块列表
sl = xtdata.get_stock_list_in_sector('沪深A股')  
print(sl[::100])  

#### 输出平安银行的相关信息 
data = xtdata.get_instrument_detail("000001.SZ")  
print(data)

#### 其他数据获取的方法请参考数据字典：http://dict.thinktrader.net/dictionary/stock.html  

```

```python
[1697558400000, 1697644800000, 1697731200000, 1697990400000, 1698076800000, 1698163200000, 1698249600000, 1698336000000, 1698595200000, 1698681600000]

['000001.SZ', '000507.SZ', '000652.SZ', '000809.SZ', '000961.SZ', '001336.SZ', '002087.SZ', '002191.SZ', '002294.SZ', '002395.SZ', '002505.SZ', '002608.SZ', '002715.SZ', '002826.SZ', '002935.SZ', '003043.SZ', '300107.SZ', '300211.SZ', '300316.SZ', '300425.SZ', '300528.SZ', '300630.SZ', '300735.SZ', '300840.SZ', '300945.SZ', '301050.SZ', '301168.SZ', '301291.SZ', '301487.SZ', '600101.SH', '600222.SH', '600351.SH', '600496.SH', '600611.SH', '600732.SH', '600846.SH', '600995.SH', '601360.SH', '601919.SH', '603088.SH', '603220.SH', '603380.SH', '603638.SH', '603826.SH', '605003.SH', '605499.SH', '688101.SH', '688215.SH', '688330.SH', '688500.SH', '688629.SH']

{'ExchangeID': 'SZ', 'InstrumentID': '000001', 'InstrumentName': '平安银行', 'ProductID': '', 'ProductName': '', 'ExchangeCode': '000001', 'UniCode': '000001', 'CreateDate': '0', 'OpenDate': '19910403', 'ExpireDate': 99999999, 'PreClose': 10.450000000000001, 'SettlementPrice': 10.450000000000001, 'UpStopPrice': 11.5, 'DownStopPrice': 9.41, 'FloatVolume': 19405546950.0, 'TotalVolume': 19405918198.0, 'LongMarginRatio': 1.7976931348623157e+308, 'ShortMarginRatio': 1.7976931348623157e+308, 'PriceTick': 0.01, 'VolumeMultiple': 1, 'MainContract': 2147483647, 'LastVolume': 2147483647, 'InstrumentStatus': 0, 'IsTrading': False, 'IsRecent': False, 'ProductTradeQuota': -1582372688, 'ContractTradeQuota': -476598553, 'ProductOpenInterestQuota': -1662614912, 'ContractOpenInterestQuota': -1582504276}


```

##### #进阶用法 - 数据服务

当您已经实现基础用法，成功获取数据后，随即可能会有新的需求：

如果我有多个策略，在不同进程中运行，都要获取数据，而 Token 只支持单点访问，该怎么办？

我们同样提供数据服务，您可以在一个进程中启动数据服务，其他进程连接该数据服务，实现您想要的效果，具体演示如下：

进程 1

```python
    ### 进程1 启动xtdatacenter监听

    from xtquant import xtdatacenter as xtdc

    xtdc.set_token('这里输入token')

    print('xtdc.init')
    xtdc.init() # 初始化行情模块，加载合约数据，会需要大约十几秒的时间
    print('done')

    # 为其他进程的xtdata提供服务时启动server，单进程使用不需要
    print('xtdc.listen')
    listen_addr = xtdc.listen(port = 58610)
    print(f'done, listen_addr:{listen_addr}')

    from xtquant import xtdata
    print('running')
    xtdata.run() #循环，维持程序运行


```

```python
xtdc.init

done
xtdc.listen
done, listen_addr:('0.0.0.0', 58610)
running


```

进程 2

```python
from xtquant import xtdata
'''
连接数据服务指定的端口
'''
xtdata.connect(port=58610)


#### 以下即可正常执行获取数据的操作
tdl = xtdata.get_trading_dates('SH')
print(tdl[-10:])

sl = xtdata.get_stock_list_in_sector('沪深A股')
print(sl[::100])

#### 结合数据字典：http://dict.thinktrader.net/dictionary/stock.html

#### 输出平安银行信息的中文名称
data = xtdata.get_instrument_detail("000001.SZ")
print(data)


```

```python
[1698249600000, 1698336000000, 1698595200000, 1698681600000, 1698768000000, 1698854400000, 1698940800000, 1699200000000, 1699286400000, 1699372800000]
['000001.SZ', '000507.SZ', '000652.SZ', '000809.SZ', '000961.SZ', '001333.SZ', '002086.SZ', '002190.SZ', '002293.SZ', '002394.SZ', '002502.SZ', '002607.SZ', '002714.SZ', '002825.SZ', '002933.SZ', '003042.SZ', '300106.SZ', '300210.SZ', '300315.SZ', '300424.SZ', '300527.SZ', '300629.SZ', '300733.SZ', '300839.SZ', '300943.SZ', '301049.SZ', '301167.SZ', '301290.SZ', '301486.SZ', '600100.SH', '600221.SH', '600350.SH', '600495.SH', '600610.SH', '600731.SH', '600845.SH', '600993.SH', '601339.SH', '601918.SH', '603086.SH', '603217.SH', '603377.SH', '603633.SH', '603822.SH', '603998.SH', '605398.SH', '688098.SH', '688211.SH', '688327.SH', '688496.SH', '688626.SH']
{'ExchangeID': 'SZ', 'InstrumentID': '000001', 'InstrumentName': '平安银行', 'ProductID': '', 'ProductName': '', 'ExchangeCode': '000001', 'UniCode': '000001', 'CreateDate': '0', 'OpenDate': '19910403', 'ExpireDate': 99999999, 'PreClose': 10.6, 'SettlementPrice': 10.6, 'UpStopPrice': 11.66, 'DownStopPrice': 9.540000000000001, 'FloatVolume': 19405546950.0, 'TotalVolume': 19405918198.0, 'LongMarginRatio': 1.7976931348623157e+308, 'ShortMarginRatio': 1.7976931348623157e+308, 'PriceTick': 0.01, 'VolumeMultiple': 1, 'MainContract': 2147483647, 'LastVolume': 2147483647, 'InstrumentStatus': 0, 'IsTrading': False, 'IsRecent': False, 'ProductTradeQuota': 0, 'ContractTradeQuota': 0, 'ProductOpenInterestQuota': 6, 'ContractOpenInterestQuota': 0}

```

遇到问题，请参考常见问题Token 使用相关

#### #3.如何在投研端中使用

##### #更新日志

###### #2023.11

#### #2023.11.01

#### #2023.11.21

#### #2023.11.22

###### #2023.12

#### #2023.12.07

#### #2023.12.08

#### #2023.12.14

#### #2023.12.20

#### #2023.12.25

#### #2024.01.05



---

