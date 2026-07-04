#!/usr/bin/env python3
"""Build PDF report: 黄可欣+TASK1.pdf using fpdf2."""

import pandas as pd
import numpy as np
from fpdf import FPDF
from datetime import datetime
import textwrap
import os

# ---- Load Data ----
DF = pd.read_csv("hongda_600331_daily.csv", encoding="utf-8-sig", parse_dates=["trade_date"])
DF["trade_date"] = pd.to_datetime(DF["trade_date"], format="%Y%m%d")
DF = DF.sort_values("trade_date").reset_index(drop=True)
DF.set_index("trade_date", inplace=True)

closes = DF["close"]
first_close = closes.iloc[0]
last_close = closes.iloc[-1]
total_return = (last_close - first_close) / first_close * 100
close_min = closes.min()
close_max = closes.max()
close_mean = closes.mean()
close_std = closes.std()
n = len(DF)

up_days = (DF["pct_chg"] > 0).sum()
down_days = (DF["pct_chg"] < 0).sum()
flat_days = (DF["pct_chg"] == 0).sum()
max_pct_chg = DF["pct_chg"].max()
min_pct_chg = DF["pct_chg"].min()
max_pct_date = DF["pct_chg"].idxmax().date()
min_pct_date = DF["pct_chg"].idxmin().date()
avg_vol = DF["vol"].mean() / 10000
avg_amount = DF["amount"].mean() / 10000
max_vol = DF["vol"].max() / 10000
max_vol_date = DF["vol"].idxmax().date()
cummax = DF["close"].cummax()
drawdown = (DF["close"] - cummax) / cummax * 100
max_dd = drawdown.min()
max_dd_date = drawdown.idxmin().date()
returns = DF["pct_chg"]

# ==================== PDF Class ====================
FONT_PATH = "/System/Library/Fonts/Supplemental/Songti.ttc"

class ReportPDF(FPDF):
    def __init__(self):
        super().__init__("P", "mm", "A4")
        self.add_font("Songti", "", FONT_PATH)
        self.add_font("Songti", "B", FONT_PATH)
        self.set_auto_page_break(True, 25)
        self.line_h = 7.875  # 1.5 * 10.5pt converted to mm (approx)
        self.content_width = 160  # A4 210 - 25*2 margins

    def header(self):
        if self.page_no() > 1:
            self.set_font("Songti", "", 8)
            self.set_text_color(180, 180, 180)
            self.cell(0, 6, "宏达股份(600331.SH) 交易数据分析报告", align="C")
            self.ln(3)
            self.set_draw_color(220, 220, 220)
            self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
            self.ln(4)

    def footer(self):
        self.set_y(-20)
        self.set_font("Songti", "", 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, str(self.page_no()), align="C")

    def title_page(self):
        self.add_page()
        self.ln(70)
        self.set_font("Songti", "B", 28)
        self.set_text_color(40, 40, 40)
        self.cell(0, 16, "Task1", align="C")
        self.ln(24)
        self.set_font("Songti", "B", 16)
        self.set_text_color(60, 60, 60)
        self.cell(0, 12, "宏达股份（600331.SH）交易数据分析报告", align="C")
        self.ln(30)
        self.set_font("Songti", "", 14)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, "黄可欣", align="C")

    def h2(self, text):
        self.ln(4)
        self.set_font("Songti", "B", 14)
        self.set_text_color(30, 30, 30)
        self.cell(0, 10, text)
        self.ln(12)
        self.set_draw_color(50, 50, 50)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(5)

    def h3(self, text):
        self.ln(3)
        self.set_font("Songti", "B", 11.5)
        self.set_text_color(50, 50, 50)
        self.cell(0, 8, text)
        self.ln(10)

    def body(self, text):
        self.set_font("Songti", "", 10.5)
        self.set_text_color(50, 50, 50)
        self.multi_cell(0, self.line_h, text, align="J")
        self.ln(1)

    def chart(self, img_path, fig_num, title, caption=None):
        """Insert a chart with figure number and title."""
        if not os.path.exists(img_path):
            self.body(f"(图表 {img_path} 缺失)")
            return
        self.ln(3)
        # Image (title is already embedded in the PNG)
        self.image(img_path, x=None, w=self.content_width)
        self.ln(4)
        # Caption
        if caption:
            self.set_font("Songti", "", 9)
            self.set_text_color(120, 120, 120)
            self.multi_cell(0, 6, caption, align="L")
        self.ln(3)

    def ensure_space(self, need_mm=100):
        """Add a new page if remaining space is less than need_mm."""
        if self.get_y() + need_mm > self.h - self.b_margin:
            self.add_page()

# ==================== Build PDF ====================
pdf = ReportPDF()

# ---- Cover ----
pdf.title_page()

# ---- Section 1: 量化交易优势 ----
pdf.add_page()
pdf.h2("一、量化交易相较于传统手工操作的优势")

pdf.h3("1.1 六大核心优势")

pdf.body(
    "第一，纪律性：消除贪婪、恐惧等情绪干扰，策略信号无条件执行，系统性地规避锚定效应、"
    "确认偏误、过度自信等认知陷阱，杜绝主观偏差。"
)
pdf.body(
    "第二，速度与效率：毫秒级响应对比手工秒级手动下单，可同时监控数百只标的而手工仅能盯三至五只，"
    "全天候无人值守运行。"
)
pdf.body(
    "第三，系统性（投资广度）：多因子选股模型可在数秒内对全市场超过五千只股票进行打分排序，"
    "统计套利策略在海量标的中发掘定价偏差，跨市场跨品种的联动监控也是量化模型的天然优势。"
)
pdf.body(
    "第四，可验证性：在实盘投入资金之前可利用五至十年的历史数据进行详尽回测，"
    "策略的胜率、最大回撤、夏普比率等关键指标均可用数字精确度量，"
    "收益归因分析可将策略收益拆解为市场贝塔和纯阿尔法。"
    "量化策略是可复现、可迭代、可传承的系统化方法论。"
)
pdf.body(
    "第五，风险管理的精细化：可实现基于凯利公式或风险平价模型的动态仓位管理，"
    "根据波动率自动调整仓位，实时监控VaR、CVaR、最大回撤和行业集中度的多维度风控仪表盘，"
    "以及当日回撤超阈值时自动暂停的实时熔断机制。"
)
pdf.body(
    "第六，成本优化：通过TWAP、VWAP等算法交易降低大单对市场的冲击成本，"
    "自动计算最优交易频率以平衡信号收益和手续费。"
)

pdf.h3("1.2 局限性与平衡")

pdf.body(
    "量化交易也有其局限性：过拟合风险是量化领域最大的陷阱，回测表现出色的策略在实盘中可能一败涂地；"
    "黑天鹅事件往往超出历史数据范围，使得基于历史统计的模型失效；"
    "策略同质化导致的拥挤交易可能引发踩踏式亏损；"
    "此外，机器缺乏定性理解能力，无法解读年报中的潜台词或感知产业趋势的微妙变化。"
    "因此，量化与主观并非对立，最理想的状态是在量化的系统性与主观的洞察力之间找到平衡。"
)

# ---- Section 2: 概念解释 ----
pdf.add_page()
pdf.h2("二、基本概念解释")

pdf.h3("2.1 K线（Candlestick Chart）")
pdf.body(
    "K线起源于18世纪日本米商本间宗久，提供四个维度的价格信息：开盘价、收盘价、最高价和最低价。"
    "核心结构包括实体（开盘价与收盘价之间的矩形）和影线（实体至最高/最低价的连线）。"
    "在中国A股市场，阳线（收盘价高于开盘价）以红色或空心表示价格上涨，阴线以绿色或实心表示下跌。"
    "常见形态：光头阳线表示买方主导、强烈看涨；十字星意味着多空均衡，可能出现趋势转折；"
    "锤子线（小实体配合长下影线）在下跌趋势中往往暗示底部反转。"
    "单根K线信号并不可靠，真正有价值的分析在于多根K线组合形成的形态（如启明星、乌云盖顶等）以及其在趋势中的位置。"
)

pdf.h3("2.2 基本面分析")
pdf.body(
    "基本面分析回答「这家公司到底值多少钱」，是基于内在价值的自下而上估值方法。"
    "核心逻辑是市场价格短期可能偏离内在价值，但长期趋向回归。分析分为三个层次："
    "宏观面关注GDP、CPI/PPI、利率和货币政策；行业面分析产业周期、原材料价格和竞争格局；"
    "公司面聚焦PE（市盈率）、PB（市净率）、ROE（净资产收益率）、营收利润增速、毛利率和经营性现金流等估值指标。"
    "优势是逻辑扎实、适合中长期投资，劣势是见效慢且财报数据滞后。"
)

pdf.h3("2.3 技术面分析")
pdf.body(
    "技术面分析回答「现在该买还是该卖」，其哲学基础为三个核心命题：价格反映一切信息、价格沿趋势运动、历史会因人性不变而重演。"
    "主要工具分为四大类：趋势类指标（MA、MACD、布林带）判断价格方向和强度；"
    "震荡类指标（RSI、KDJ、威廉指标）识别超买超卖；形态分析（头肩顶/底、W底/M顶、三角形整理）预判反转或延续；"
    "量价分析（放量上涨为强势、缩量上涨动能不足、放量下跌为恐慌、缩量下跌意味卖盘枯竭），在A股市场「量在价先」是重要实战法则。"
)

pdf.h3("2.4 三者关系")
pdf.body(
    "基本面、技术面和K线并非对立，而是互补的分析维度：基本面回答「买什么」的选股问题（时间跨度以季度至年度计），"
    "技术面回答「何时买卖」的择时问题（时间跨度以分钟至周度计），K线则是每个交易日多空博弈的实时仪表盘。"
    "实战中的经典配合路径是：先用基本面筛选优质公司，再用技术面寻找最佳买卖点，最后用K线形态确认具体入场和出场时机。"
    "三者结合，方能形成相对完整的投资判断体系。"
)

# ---- Section 3: Python 实现 ----
pdf.add_page()
pdf.h2("三、Python 编程实现")

pdf.h3("3.1 数据获取")
pdf.body(
    f"通过Tushare数据接口获取宏达股份（股票代码600331.SH）在过去一年"
    f"（2025年7月4日至2026年7月3日）内共{n}个交易日的日线行情数据，"
    f"包含开盘价（open）、最高价（high）、最低价（low）、收盘价（close）、"
    f"前收盘价（pre-close）、涨跌额（change）、涨跌幅（pct-chg）、成交量（vol）"
    f"和成交额（amount）共十个字段。"
)
pdf.body(
    f"数据基本统计特征：收盘价区间为¥{close_min:.2f}至¥{close_max:.2f}，"
    f"均值为¥{close_mean:.2f}，中位数为¥{closes.median():.2f}，"
    f"标准差为¥{close_std:.2f}。期内累计涨跌幅为{total_return:+.2f}%，"
    f"最大单日涨幅为+{max_pct_chg:.2f}%（{max_pct_date}），"
    f"最大单日跌幅为{min_pct_chg:.2f}%（{min_pct_date}）。"
    f"在{n}个交易日中，上涨{up_days}天（占比{up_days/n*100:.1f}%），"
    f"下跌{down_days}天（占比{down_days/n*100:.1f}%）。"
)

pdf.h3("3.2 每日收盘价曲线图")
pdf.body(
    "基于上述数据，使用Python的matplotlib库绘制了收盘价走势图（图1），并叠加了"
    "MA5、MA10、MA20、MA60四条移动平均线。从图中可以清晰观察到，宏达股份的股价在"
    "过去一年中经历了明显的「冲高回落」走势：2025年下半年在¥8.5至¥12区间内温和波动，"
    "2026年初开始快速拉升并于3月初达到峰值，随后进入持续回调阶段，至7月初报收于"
    f"¥{last_close:.2f}。当前均线系统呈空头排列状态，短期均线位于长期均线之下，"
    "表明市场情绪仍偏谨慎。"
)

pdf.chart("chart1_close_ma.png", "图1", "宏达股份(600331.SH)收盘价与均线走势",
          "注：红色线为每日收盘价，橙色/蓝色/紫色/青色线分别为MA5/MA10/MA20/MA60均线，"
          "箭头标注了区间最高价点和最低价点。")

pdf.h3("3.3 K线图")
pdf.body(
    "图2展示了最近90个交易日的标准K线图（OHLC蜡烛图），遵循A股市场红涨绿跌的"
    "配色惯例。上方面板为价格K线，下方面板为对应交易日的成交量。图中红色阳线表示"
    "当日收盘价高于开盘价（上涨），绿色阴线表示收盘价低于开盘价（下跌）。"
    "从K线形态来看，2026年4月下旬至5月上旬出现了一段较为明显的连阳上涨行情，"
    "但5月中旬之后阴线显著增多，且出现了多根带有较长上影线的K线，显示上方抛压较重、"
    "买方力量不足。"
)

pdf.chart("chart2_kline.png", "图2", "宏达股份(600331.SH) K线图（近90个交易日）",
          "注：上方为OHLC蜡烛图（红色阳线、绿色阴线），下方为成交量副图。")

pdf.ensure_space(110)
pdf.h3("3.4 成交量分析")
pdf.body(
    f"图3展示了每日成交量分布，红色柱表示当日为上涨日的成交量，绿色柱表示下跌日的成交量，"
    f"虚线为日均成交量水平（约{avg_vol:.0f}万手）。从量价配合的角度分析，"
    f"2026年1月底至2月初（股价快速拉升阶段）和2026年3月初（股价见顶阶段）的成交量"
    f"显著放大，其中2026年1月30日达到了区间最大值{max_vol:.0f}万手。"
    f"值得注意的是，在4月之后的回调阶段，成交量整体呈萎缩趋势，下跌日的成交量往往"
    f"高于上涨日，这通常被视为资金持续流出的信号。"
)

pdf.chart("chart3_volume.png", "图3", "宏达股份(600331.SH)每日成交量分布",
          "注：红色柱为上涨日成交量，绿色柱为下跌日成交量，虚线为日均成交量参考线。")

pdf.ensure_space(120)
pdf.h3("3.5 收益分布分析")
pdf.body(
    f"图4展示了日涨跌幅的频率分布直方图，并在其上叠加了正态分布拟合曲线。"
    f"宏达股份过去一年日涨跌幅的均值为{returns.mean():+.2f}%，"
    f"标准差为{returns.std():.2f}%，偏度为{returns.skew():.2f}，"
    f"峰度为{returns.kurtosis():.2f}。分布呈现轻微的"
    f"{'正偏态（右偏），意味着出现极端正收益的概率略高' if returns.skew()>0 else '负偏态（左偏）'}。"
    f"峰度值为{returns.kurtosis():.2f}，"
    f"{'高于正态分布的峰度（3.0），表明分布具有"厚尾"特征，极端涨跌出现的频率相对较高' if returns.kurtosis()>3 else '低于正态分布峰度'}。"
)

pdf.chart("chart4_returns_dist.png", "图4", "宏达股份(600331.SH)日涨跌幅分布",
          "注：红色直方图为上涨日分布，绿色为下跌日，黑色曲线为正态分布拟合，"
          "虚线为±1σ和±2σ标准差范围，右上角标注了关键统计指标。")

pdf.h3("3.6 综合趋势仪表盘")
pdf.body(
    "图5以双面板布局整合了价格趋势和成交量两个维度的信息。上方面板展示收盘价与MA20、"
    "MA60均线的关系，并标注了MA20与MA60的金叉（红色向上三角）和死叉（绿色向下三角）"
    "信号以及日内波动区间带。下方面板为按涨跌分色的成交量柱状图，叠加20日滚动均量线"
    "以平滑短期波动。从仪表盘可以直观地看到，MA20与MA60在2026年2月下旬出现金叉信号后，"
    "股价加速上行；但自2026年5月中旬的显著死叉信号以来，价格持续受到均线压制，"
    "目前仍处于空头格局中。区间最大回撤为{abs(max_dd):.2f}%（出现在{max_dd_date}），"
    "提示该股具有较高的价格波动风险。"
)

pdf.chart("chart5_dashboard.png", "图5", "宏达股份(600331.SH)综合趋势仪表盘",
          "注：上方为收盘价+MA20/MA60+金叉死叉信号+日内波动区间带，"
          "下方为成交量+20日滚动均量线。")

pdf.ensure_space(80)
pdf.h3("3.7 数据输出")
pdf.body(
    f"已将全部{n}个交易日的原始行情数据保存为CSV格式文件（hongda_600331_daily.csv），"
    f"编码为UTF-8 with BOM，包含trade-date、open、high、low、close、pre-close、change、"
    f"pct-chg、vol、amount共十个字段，可在Excel、Python（pandas）或其他数据分析工具中"
    f"直接读取使用，为后续任务（如多因子建模、回测系统搭建等）提供了标准化的基础数据。"
)

# ---- 免责声明 + 数据来源（最后一页底部） ----
pdf.ln(10)
pdf.set_font("Songti", "", 10)
pdf.set_text_color(200, 50, 50)
pdf.cell(0, 8, "免责声明：本报告仅供学习研究参考，不构成任何投资建议。投资有风险，入市需谨慎。", align="C")
pdf.ln(8)
pdf.set_font("Songti", "", 9)
pdf.set_text_color(150, 150, 150)
pdf.cell(0, 6, "数据来源：Tushare", align="C")

# ---- Output ----
output_path = "黄可欣+TASK1.pdf"
pdf.output(output_path)
print(f"PDF saved: {output_path}")
print(f"Pages: {pdf.page_no()}")
