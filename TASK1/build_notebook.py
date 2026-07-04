#!/usr/bin/env python3
"""Generate Jupyter Notebook for 宏达股份(600331.SH) visualization analysis."""

import json

CELL_MD = "markdown"
CELL_CODE = "code"

def md_cell(source_lines):
    source = "\n".join(source_lines)
    # nbformat v4 requires source as a list of strings or a single string
    return {
        "cell_type": CELL_MD,
        "metadata": {},
        "source": source.splitlines(True) if source else [""],
    }

def code_cell(source_lines):
    source = "\n".join(source_lines)
    return {
        "cell_type": CELL_CODE,
        "metadata": {},
        "source": source.splitlines(True) if source else [""],
        "outputs": [],
        "execution_count": None,
    }

cells = []

# =================== Cell 0: Title ===================
cells.append(md_cell([
    "# 宏达股份 (600331.SH) 交易数据可视化分析",
    "",
    "**数据范围**：2025-07-04 至 2026-07-03 | 共 242 个交易日",
    "",
    "**行业**：农药化肥 | **地区**：四川 | **属性**：地方国企（四川省国资委）",
]))

# =================== Cell 1: Environment Setup ===================
cells.append(md_cell([
    "## 1. 环境准备与依赖安装",
]))

cells.append(code_cell([
    "%pip install -q pandas matplotlib mplfinance numpy scipy",
]))

cells.append(code_cell([
    'import pandas as pd',
    'import numpy as np',
    'import matplotlib.pyplot as plt',
    'import matplotlib.dates as mdates',
    'import matplotlib.ticker as mticker',
    'from matplotlib.patches import FancyBboxPatch',
    'import warnings',
    'warnings.filterwarnings("ignore")',
    '',
    "# ---- 中文字体 & A股配色 ----",
    '# macOS 优先 PingFang SC，回退 Heiti SC / Arial Unicode MS',
    'for font in ["PingFang SC", "Heiti SC", "Arial Unicode MS", "SimHei"]:',
    '    try:',
    '        plt.rcParams["font.sans-serif"] = [font]',
    '        plt.rcParams["axes.unicode_minus"] = False',
    '        fig = plt.figure()',
    '        fig.text(0.5, 0.5, "测试", fontsize=12)',
    '        plt.close(fig)',
    '        print(f"✓ 中文字体: {font}")',
    '        break',
    '    except:',
    '        continue',
    '',
    '# A股配色：红涨绿跌',
    'COLOR_UP = "#e74c3c"       # 涨/阳线 = 红色',
    'COLOR_DOWN = "#27ae60"     # 跌/阴线 = 绿色',
    'COLOR_MA5 = "#f39c12"      # MA5 橙色',
    'COLOR_MA10 = "#3498db"     # MA10 蓝色',
    'COLOR_MA20 = "#9b59b6"     # MA20 紫色',
    'COLOR_MA60 = "#1abc9c"     # MA60 青色',
    'COLOR_CLOSE = "#e74c3c"    # 收盘价线 红色',
    '',
    'plt.rcParams.update({',
    '    "figure.dpi": 100,',
    '    "figure.figsize": (14, 7),',
    '    "savefig.dpi": 150,',
    '    "savefig.bbox": "tight",',
    '    "axes.grid": True,',
    '    "grid.alpha": 0.3,',
    '})',
    '',
    'print("环境准备完成 ✓")',
]))

# =================== Cell 2: Load Data ===================
cells.append(md_cell([
    "## 2. 数据加载与预处理",
]))

cells.append(code_cell([
    "# 读取 CSV 数据",
    'DF = pd.read_csv(',
    '    "hongda_600331_daily.csv",',
    '    encoding="utf-8-sig",',
    '    parse_dates=["trade_date"],',
    ')',
    '',
    '# 日期列转 datetime，设为 index',
    'DF["trade_date"] = pd.to_datetime(DF["trade_date"], format="%Y%m%d")',
    'DF = DF.sort_values("trade_date").reset_index(drop=True)',
    'DF.set_index("trade_date", inplace=True)',
    '',
    '# 计算均线',
    'DF["MA5"]  = DF["close"].rolling(5).mean()',
    'DF["MA10"] = DF["close"].rolling(10).mean()',
    'DF["MA20"] = DF["close"].rolling(20).mean()',
    'DF["MA60"] = DF["close"].rolling(60).mean()',
    '',
    '# 成交量单位转换为万手',
    'DF["vol_wan"] = DF["vol"] / 10000',
    'DF["amount_wan"] = DF["amount"] / 10000',
    '',
    '# 涨跌标记列',
    'DF["is_up"] = DF["pct_chg"] > 0',
    '',
    '# 数据概览',
    'print(f"数据量: {len(DF)} 个交易日")',
    'print(f"时间范围: {DF.index[0].date()} ~ {DF.index[-1].date()}")',
    'print(f"价格区间: ¥{DF.close.min():.2f} ~ ¥{DF.close.max():.2f}")',
    'DF.head()',
]))

# =================== Cell 3: Close + MA ===================
cells.append(md_cell([
    "## 3. 收盘价 + 均线走势图",
]))

cells.append(code_cell([
    "fig, ax = plt.subplots(figsize=(14, 6))",
    "",
    "# 收盘价",
    'ax.plot(DF.index, DF["close"], color=COLOR_CLOSE, linewidth=1.8, label="收盘价", zorder=5)',
    "",
    "# 填充区间（收盘价下方）",
    'ax.fill_between(DF.index, DF["close"].min() - 1, DF["close"], alpha=0.06, color=COLOR_CLOSE)',
    "",
    "# 均线",
    'ma_config = [',
    '    ("MA5",  COLOR_MA5,  1.0),',
    '    ("MA10", COLOR_MA10, 1.0),',
    '    ("MA20", COLOR_MA20, 1.2),',
    '    ("MA60", COLOR_MA60, 1.4),',
    "]",
    "for name, color, lw in ma_config:",
    '    ax.plot(DF.index, DF[name], color=color, linewidth=lw, label=name, alpha=0.85)',
    "",
    "# 标注最高/最低点",
    'max_idx = DF["close"].idxmax()',
    'min_idx = DF["close"].idxmin()',
    'ax.annotate(f"¥{DF["close"].max():.2f}", xy=(max_idx, DF["close"].max()),',
    '            xytext=(0, 12), textcoords="offset points", fontsize=10,',
    '            color=COLOR_UP, fontweight="bold",',
    '            arrowprops=dict(arrowstyle="->", color=COLOR_UP),',
    '            ha="center")',
    'ax.annotate(f"¥{DF["close"].min():.2f}", xy=(min_idx, DF["close"].min()),',
    '            xytext=(0, -18), textcoords="offset points", fontsize=10,',
    '            color=COLOR_DOWN, fontweight="bold",',
    '            arrowprops=dict(arrowstyle="->", color=COLOR_DOWN),',
    '            ha="center")',
    "",
    "ax.set_title(\"宏达股份 (600331.SH) 收盘价与均线走势\", fontsize=16, fontweight=\"bold\", pad=15)",
    "ax.set_xlabel(\"日期\", fontsize=12)",
    "ax.set_ylabel(\"价格 (¥)\", fontsize=12)",
    "ax.legend(loc=\"upper left\", framealpha=0.9, fontsize=9)",
    "ax.xaxis.set_major_formatter(mdates.DateFormatter(\"%Y-%m\"))",
    "ax.xaxis.set_major_locator(mdates.MonthLocator(interval=1))",
    "plt.xticks(rotation=45, ha=\"right\")",
    "plt.tight_layout()",
    "plt.show()",
]))

# =================== Cell 4: K-line ===================
cells.append(md_cell([
    "## 4. K 线图（最近 90 个交易日）",
]))

cells.append(code_cell([
    "# 使用 mplfinance 绘制标准 K 线图",
    "import mplfinance as mpf",
    "",
    "# 取最近 90 个交易日",
    'df_kline = DF[["open", "high", "low", "close", "vol"]].tail(90).copy()',
    "",
    "# 自定义 A 股配色：红涨绿跌",
    "mc = mpf.make_marketcolors(",
    '    up=COLOR_UP, down=COLOR_DOWN,',
    '    edge="inherit",',
    '    wick="inherit",',
    '    volume={"up": COLOR_UP, "down": COLOR_DOWN},',
    ")",
    "s = mpf.make_mpf_style(marketcolors=mc, gridstyle=\"--\", gridaxis=\"both\")",
    "",
    "mpf.plot(",
    "    df_kline,",
    "    type=\"candle\",",
    "    style=s,",
    '    title="\\n宏达股份 (600331.SH) K线图 (近 90 日)",',
    '    ylabel="价格 (¥)",',
    '    ylabel_lower="成交量 (手)",',
    "    volume=True,",
    "    figratio=(14, 7),",
    "    figscale=1.0,",
    "    mav=(5, 10, 20, 60),",
    "    panel_ratios=(3, 1),",
    "    tight_layout=True,",
    ")",
]))

# =================== Cell 5: Volume ===================
cells.append(md_cell([
    "## 5. 成交量分布",
]))

cells.append(code_cell([
    "fig, ax = plt.subplots(figsize=(14, 5))",
    "",
    "# 按涨跌分别着色",
    'up_mask = DF["is_up"]',
    'down_mask = ~DF["is_up"]',
    'ax.bar(DF.index[up_mask], DF.loc[up_mask, "vol_wan"],',
    '       color=COLOR_UP, alpha=0.6, width=1.2, label="上涨日")',
    'ax.bar(DF.index[down_mask], DF.loc[down_mask, "vol_wan"],',
    '       color=COLOR_DOWN, alpha=0.6, width=1.2, label="下跌日")',
    "",
    "# 日均成交量线",
    'avg_vol = DF["vol_wan"].mean()',
    "ax.axhline(y=avg_vol, color=\"#333\", linestyle=\"--\", linewidth=1.0, alpha=0.7,",
    '           label=f"日均成交量 ({avg_vol:.0f} 万手)")',
    "",
    "ax.set_title(\"宏达股份 (600331.SH) 每日成交量\", fontsize=16, fontweight=\"bold\", pad=15)",
    "ax.set_xlabel(\"日期\", fontsize=12)",
    "ax.set_ylabel(\"成交量 (万手)\", fontsize=12)",
    "ax.legend(loc=\"upper left\", fontsize=9)",
    "ax.xaxis.set_major_formatter(mdates.DateFormatter(\"%Y-%m\"))",
    "ax.xaxis.set_major_locator(mdates.MonthLocator(interval=1))",
    "plt.xticks(rotation=45, ha=\"right\")",
    "plt.tight_layout()",
    "plt.show()",
]))

# =================== Cell 6: Returns Distribution ===================
cells.append(md_cell([
    "## 6. 每日涨跌幅分布",
]))

cells.append(code_cell([
    "from scipy import stats",
    "",
    "fig, ax = plt.subplots(figsize=(14, 5))",
    "",
    'returns = DF["pct_chg"]',
    'mu = returns.mean()',
    'sigma = returns.std()',
    "",
    "# 直方图",
    "n, bins, patches = ax.hist(returns, bins=40, alpha=0.7, density=True,",
    '                           color="#5d9cec", edgecolor="white", linewidth=0.5)',
    "",
    "# 涨跌区域着色",
    "for b, p, left_edge in zip(bins, patches, bins[:-1]):",
    "    if left_edge < 0:",
    "        p.set_facecolor(COLOR_DOWN)",
    "    else:",
    "        p.set_facecolor(COLOR_UP)",
    "",
    "# 正态分布拟合",
    "x_fit = np.linspace(returns.min(), returns.max(), 200)",
    "y_fit = stats.norm.pdf(x_fit, mu, sigma)",
    'ax.plot(x_fit, y_fit, "k-", linewidth=2, alpha=0.8, label=f"N({mu:.2f}%, {sigma:.2f}%)")',
    "",
    "# 标注均值 ± 1σ / 2σ",
    "for s, color, label in [(1, \"#e67e22\", \"±1σ\"), (2, \"#c0392b\", \"±2σ\")]:",
    '    ax.axvline(mu + s * sigma, color=color, linestyle="--", alpha=0.5, linewidth=1)',
    '    ax.axvline(mu - s * sigma, color=color, linestyle="--", alpha=0.5, linewidth=1)',
    '    ax.text(mu + s * sigma, max(n) * 0.85, f"+{s}σ", fontsize=8, color=color, ha="center")',
    '    ax.text(mu - s * sigma, max(n) * 0.85, f"-{s}σ", fontsize=8, color=color, ha="center")',
    "",
    "# 均值线",
    'ax.axvline(mu, color="#2c3e50", linestyle="-", linewidth=1.5, label=f"均值 {mu:.2f}%")',
    "",
    "# 统计标注",
    'up_pct = (returns > 0).sum() / len(returns) * 100',
    'down_pct = (returns < 0).sum() / len(returns) * 100',
    'stats_text = (f"均值: {mu:+.2f}%  |  标准差: {sigma:.2f}%\\n"',
    '              f"上涨占比: {up_pct:.1f}%  |  下跌占比: {down_pct:.1f}%\\n"',
    '              f"偏度: {returns.skew():.2f}  |  峰度: {returns.kurtosis():.2f}")',
    'ax.text(0.02, 0.95, stats_text,',
    '        transform=ax.transAxes, fontsize=10, va="top",',
    '        bbox=dict(boxstyle="round,pad=0.5", fc="white", ec="#ddd", alpha=0.9))',
    "",
    "ax.set_title(\"宏达股份 (600331.SH) 日涨跌幅分布\", fontsize=16, fontweight=\"bold\", pad=15)",
    "ax.set_xlabel(\"日涨跌幅 (%)\", fontsize=12)",
    "ax.set_ylabel(\"概率密度\", fontsize=12)",
    "ax.legend(loc=\"upper right\", fontsize=9)",
    "plt.tight_layout()",
    "plt.show()",
]))

# =================== Cell 7: Stats ===================
cells.append(md_cell([
    "## 7. 统计分析",
]))

cells.append(code_cell([
    "# ---- 基础统计 ----",
    'stats_df = DF[["open", "high", "low", "close", "pct_chg", "vol_wan", "amount_wan"]].describe()',
    "stats_df = stats_df.round(2)",
    "stats_df.columns = [\"开盘价\", \"最高价\", \"最低价\", \"收盘价\", \"涨跌幅(%)\", \"成交量(万手)\", \"成交额(万元)\"]",
    'print("=" * 60)',
    'print("  基础统计量")',
    'print("=" * 60)',
    "display(stats_df)",
    "",
    "# ---- 涨跌统计 ----",
    'up_days   = DF["is_up"].sum()',
    'down_days = (~DF["is_up"]).sum()',
    'flat_days = (DF["pct_chg"] == 0).sum()',
    'total = len(DF)',
    "",
    'print("\\n" + "=" * 60)',
    'print("  涨跌统计")',
    'print("=" * 60)',
    'print(f"上涨天数: {up_days:>5d}  ({up_days/total*100:5.1f}%)")',
    'print(f"下跌天数: {down_days:>5d}  ({down_days/total*100:5.1f}%)")',
    'print(f"平盘天数: {flat_days:>5d}")',
    'print(f"最大单日涨幅: +{DF["pct_chg"].max():.2f}%  ({DF["pct_chg"].idxmax().date()})")',
    'print(f"最大单日跌幅: {DF["pct_chg"].min():.2f}%  ({DF["pct_chg"].idxmin().date()})")',
    "",
    "# ---- 最大回撤 ----",
    'cummax = DF["close"].cummax()',
    'drawdown = (DF["close"] - cummax) / cummax * 100',
    'max_dd = drawdown.min()',
    'max_dd_date = drawdown.idxmin()',
    'print(f"\\n最大回撤: {max_dd:.2f}%  (日期: {max_dd_date.date()})")',
    "",
    "# ---- 季度表现 ----",
    'DF["quarter"] = DF.index.to_period("Q")',
    'quarter_stats = DF.groupby("quarter").agg(',
    '    交易日数=("close", "count"),',
    '    期初价=("close", "first"),',
    '    期末价=("close", "last"),',
    '    最低=("close", "min"),',
    '    最高=("close", "max"),',
    '    均价=("close", "mean"),',
    ").round(2)",
    "",
    '# 季度涨跌幅',
    'quarter_stats["涨跌幅(%)"] = ((quarter_stats["期末价"] - quarter_stats["期初价"]) / quarter_stats["期初价"] * 100).round(2)',
    "",
    'print("\\n" + "=" * 60)',
    'print("  季度表现")',
    'print("=" * 60)',
    "display(quarter_stats)",
]))

# =================== Cell 8: Dashboard ===================
cells.append(md_cell([
    "## 8. 综合趋势仪表盘",
]))

cells.append(code_cell([
    "fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 9), gridspec_kw={\"height_ratios\": [2, 1]})",
    'fig.suptitle("宏达股份 (600331.SH) 综合趋势分析", fontsize=18, fontweight="bold", y=0.98)',
    "",
    "# ---- 上窗：收盘价 + MA20/60 ----",
    'ax1.plot(DF.index, DF["close"], color=COLOR_CLOSE, linewidth=1.5, alpha=0.9, label="收盘价")',
    'ax1.plot(DF.index, DF["MA20"], color=COLOR_MA20, linewidth=1.5, alpha=0.8, label="MA20")',
    'ax1.plot(DF.index, DF["MA60"], color=COLOR_MA60, linewidth=1.8, alpha=0.8, label="MA60", linestyle="--")',
    "",
    "# 价格区间带",
    'ax1.fill_between(DF.index, DF["low"], DF["high"], alpha=0.12, color=COLOR_CLOSE, label="日内波动区间")',
    "",
    "# MA 金叉死叉标注",
    'ma20_vals = DF["MA20"].values',
    'ma60_vals = DF["MA60"].values',
    "for i in range(1, len(DF)):",
    "    if pd.notna(ma20_vals[i]) and pd.notna(ma60_vals[i]) and pd.notna(ma20_vals[i-1]) and pd.notna(ma60_vals[i-1]):",
    "        # 金叉",
    "        if ma20_vals[i-1] <= ma60_vals[i-1] and ma20_vals[i] > ma60_vals[i]:",
    '            ax1.scatter(DF.index[i], DF["close"].iloc[i], marker="^", color=COLOR_UP, s=80, zorder=10)',
    "        # 死叉",
    "        elif ma20_vals[i-1] >= ma60_vals[i-1] and ma20_vals[i] < ma60_vals[i]:",
    '            ax1.scatter(DF.index[i], DF["close"].iloc[i], marker="v", color=COLOR_DOWN, s=80, zorder=10)',
    "",
    "# 标最高/最低",
    'ax1.annotate(f"最高 ¥{DF["close"].max():.2f}",',
    '            xy=(DF["close"].idxmax(), DF["close"].max()),',
    '            xytext=(-60, 15), textcoords="offset points",',
    '            fontsize=10, color=COLOR_UP, fontweight="bold",',
    '            arrowprops=dict(arrowstyle="->", color=COLOR_UP, lw=1.5))',
    'ax1.annotate(f"最低 ¥{DF["close"].min():.2f}",',
    '            xy=(DF["close"].idxmin(), DF["close"].min()),',
    '            xytext=(40, -20), textcoords="offset points",',
    '            fontsize=10, color=COLOR_DOWN, fontweight="bold",',
    '            arrowprops=dict(arrowstyle="->", color=COLOR_DOWN, lw=1.5))',
    "",
    "ax1.set_ylabel(\"价格 (¥)\", fontsize=12)",
    "ax1.legend(loc=\"upper left\", fontsize=8, ncol=4)",
    "ax1.xaxis.set_major_formatter(mdates.DateFormatter(\"%Y-%m\"))",
    "ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=1))",
    "plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45, ha=\"right\")",
    "",
    "# ---- 下窗：成交量 + 均量 ----",
    'up_df = DF[DF["is_up"]]',
    'down_df = DF[~DF["is_up"]]',
    'ax2.bar(up_df.index, up_df["vol_wan"], color=COLOR_UP, alpha=0.5, width=1.5, label="上涨")',
    'ax2.bar(down_df.index, down_df["vol_wan"], color=COLOR_DOWN, alpha=0.5, width=1.5, label="下跌")',
    "",
    "# 20日滚动均量",
    'DF["vol_ma20"] = DF["vol_wan"].rolling(20).mean()',
    'ax2.plot(DF.index, DF["vol_ma20"], color="#2c3e50", linewidth=1.2, label="20日均量")',
    "",
    "ax2.set_ylabel(\"成交量 (万手)\", fontsize=12)",
    "ax2.set_xlabel(\"日期\", fontsize=12)",
    "ax2.legend(loc=\"upper left\", fontsize=8)",
    "ax2.xaxis.set_major_formatter(mdates.DateFormatter(\"%Y-%m\"))",
    "ax2.xaxis.set_major_locator(mdates.MonthLocator(interval=1))",
    "plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha=\"right\")",
    "",
    "plt.tight_layout()",
    "plt.show()",
]))

# =================== Cell 9: Summary ===================
cells.append(md_cell([
    "## 总结",
    "",
    "以上 notebook 用纯代码实现了宏达股份（600331.SH）过去一年交易数据的完整可视化分析，包括：",
    "",
    "- **价格趋势**：收盘价 + MA5/10/20/60 均线叠加，金叉/死叉信号标注",
    "- **K 线图**：标准 OHLC 蜡烛图 + 成交量副图（mplfinance）",
    "- **成交量**：按涨跌分别着色的成交量分布 + 均量线",
    "- **收益分布**：日涨跌幅直方图 + 正态分布拟合 + 统计指标",
    "- **统计汇总**：describe + 涨跌统计 + 最大回撤 + 季度分组表现",
    "- **综合仪表盘**：双面板价格+成交量联动视图",
    "",
    "---",
    "",
    "*参数变量 `SYMBOL`、`CSV_FILE` 集中在 Cell 2 顶部，修改后可直接分析其他股票。*",
    "*数据来源：Tushare | 免责声明：本报告仅供参考，不构成投资建议。*",
]))

# =================== Build Notebook ===================
notebook = {
    "cells": cells,
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        },
        "language_info": {
            "name": "python",
            "version": "3.13.12",
        },
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}

output_path = "/Users/huangkexin/dev/quant_study/hongda_600331_visual.ipynb"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(notebook, f, ensure_ascii=False, indent=1)

print(f"Notebook saved: {output_path}")
print(f"Cells: {len(cells)} ({sum(1 for c in cells if c['cell_type']=='markdown')} markdown + {sum(1 for c in cells if c['cell_type']=='code')} code)")
