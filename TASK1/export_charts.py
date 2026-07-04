#!/usr/bin/env python3
"""Export 5 charts as PNG for the PDF report."""

import pandas as pd
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.font_manager as fm
from scipy import stats
import os

# ---- Font & Config ----
# Explicitly register Songti SC from system font file
FONT_PATH = "/System/Library/Fonts/Supplemental/Songti.ttc"
fm.fontManager.addfont(FONT_PATH)
prop = fm.FontProperties(fname=FONT_PATH)
FONT_NAME = prop.get_name()
print(f"Registered font: {FONT_NAME}")

mpl.rcParams["font.family"] = "sans-serif"
mpl.rcParams["font.sans-serif"] = [FONT_NAME, "STSong", "SimSun", "DejaVu Sans"]
mpl.rcParams["axes.unicode_minus"] = False
mpl.rcParams["figure.dpi"] = 100
mpl.rcParams["savefig.dpi"] = 200
mpl.rcParams["savefig.bbox"] = "tight"

print(f"rcParams font.sans-serif: {mpl.rcParams['font.sans-serif']}")

COLOR_UP = "#e74c3c"
COLOR_DOWN = "#27ae60"
COLOR_MA5 = "#f39c12"
COLOR_MA10 = "#3498db"
COLOR_MA20 = "#9b59b6"
COLOR_MA60 = "#1abc9c"
COLOR_CLOSE = "#e74c3c"

# ---- Load Data ----
DF = pd.read_csv(
    "hongda_600331_daily.csv",
    encoding="utf-8-sig",
    parse_dates=["trade_date"],
)
DF["trade_date"] = pd.to_datetime(DF["trade_date"], format="%Y%m%d")
DF = DF.sort_values("trade_date").reset_index(drop=True)
DF.set_index("trade_date", inplace=True)

DF["MA5"] = DF["close"].rolling(5).mean()
DF["MA10"] = DF["close"].rolling(10).mean()
DF["MA20"] = DF["close"].rolling(20).mean()
DF["MA60"] = DF["close"].rolling(60).mean()
DF["vol_wan"] = DF["vol"] / 10000
DF["is_up"] = DF["pct_chg"] > 0

print(f"Loaded {len(DF)} rows, {DF.index[0].date()} ~ {DF.index[-1].date()}")

# ==================== Chart 1: Close + MA ====================
print("Generating chart 1...")
fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(DF.index, DF["close"], color=COLOR_CLOSE, linewidth=1.8, label="收盘价", zorder=5)
ax.fill_between(DF.index, DF["close"].min() - 1, DF["close"], alpha=0.06, color=COLOR_CLOSE)
ma_cfg = [("MA5", COLOR_MA5, 1.0), ("MA10", COLOR_MA10, 1.0),
          ("MA20", COLOR_MA20, 1.2), ("MA60", COLOR_MA60, 1.4)]
for name, color, lw in ma_cfg:
    ax.plot(DF.index, DF[name], color=color, linewidth=lw, label=name, alpha=0.85)

max_idx, min_idx = DF["close"].idxmax(), DF["close"].idxmin()
ax.annotate(f'¥{DF["close"].max():.2f}', xy=(max_idx, DF["close"].max()),
            xytext=(0, 12), textcoords="offset points", fontsize=9, color=COLOR_UP, fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=COLOR_UP), ha="center")
ax.annotate(f'¥{DF["close"].min():.2f}', xy=(min_idx, DF["close"].min()),
            xytext=(0, -18), textcoords="offset points", fontsize=9, color=COLOR_DOWN, fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=COLOR_DOWN), ha="center")

ax.set_title("图 1  宏达股份(600331.SH)收盘价与均线走势", fontsize=13, fontweight="bold", pad=12)
ax.set_xlabel("日期", fontsize=10)
ax.set_ylabel("价格 (¥)", fontsize=10)
ax.legend(loc="upper left", framealpha=0.9, fontsize=8)
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
fig.savefig("chart1_close_ma.png")
plt.close(fig)

# ==================== Chart 2: K-line ====================
print("Generating chart 2...")
import mplfinance as mpf
df_kline = DF[["open", "high", "low", "close", "vol"]].tail(90).copy()
df_kline.rename(columns={"vol": "volume"}, inplace=True)
mc = mpf.make_marketcolors(up=COLOR_UP, down=COLOR_DOWN, edge="inherit", wick="inherit",
                            volume={"up": COLOR_UP, "down": COLOR_DOWN})
s = mpf.make_mpf_style(
    marketcolors=mc, gridstyle="--", gridaxis="both",
    rc={
        "font.family": "sans-serif",
        "font.sans-serif": [FONT_NAME, "DejaVu Sans"],
        "axes.unicode_minus": False,
    },
)
fig, axes = mpf.plot(df_kline, type="candle", style=s, volume=True,
                     mav=(5, 10, 20, 60), panel_ratios=(3, 1),
                     title="\n图 2  宏达股份(600331.SH) K线图 (近 90 个交易日)",
                     ylabel="价格 (¥)", ylabel_lower="成交量 (手)",
                     figratio=(12, 6), figscale=1.0, tight_layout=True,
                     returnfig=True, savefig=dict(fname="chart2_kline.png", dpi=200, bbox_inches="tight"))
plt.close(fig)

# ==================== Chart 3: Volume ====================
print("Generating chart 3...")
fig, ax = plt.subplots(figsize=(12, 4))
up_mask = DF["is_up"]
ax.bar(DF.index[up_mask], DF.loc[up_mask, "vol_wan"],
       color=COLOR_UP, alpha=0.6, width=1.5, label="上涨日")
ax.bar(DF.index[~up_mask], DF.loc[~up_mask, "vol_wan"],
       color=COLOR_DOWN, alpha=0.6, width=1.5, label="下跌日")
avg_vol = DF["vol_wan"].mean()
ax.axhline(y=avg_vol, color="#333", linestyle="--", linewidth=1.0, alpha=0.7,
           label=f'日均成交量 ({avg_vol:.0f} 万手)')
ax.set_title("图 3  宏达股份(600331.SH)每日成交量分布", fontsize=13, fontweight="bold", pad=12)
ax.set_xlabel("日期", fontsize=10)
ax.set_ylabel("成交量 (万手)", fontsize=10)
ax.legend(loc="upper left", fontsize=8)
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
fig.savefig("chart3_volume.png")
plt.close(fig)

# ==================== Chart 4: Returns Distribution ====================
print("Generating chart 4...")
fig, ax = plt.subplots(figsize=(12, 4.5))
returns = DF["pct_chg"]
mu, sigma = returns.mean(), returns.std()
n, bins, patches = ax.hist(returns, bins=40, alpha=0.7, density=True,
                           color="#5d9cec", edgecolor="white", linewidth=0.5)
for b, p, left_edge in zip(bins, patches, bins[:-1]):
    p.set_facecolor(COLOR_UP if left_edge >= 0 else COLOR_DOWN)

x_fit = np.linspace(returns.min(), returns.max(), 200)
y_fit = stats.norm.pdf(x_fit, mu, sigma)
ax.plot(x_fit, y_fit, "k-", linewidth=2, alpha=0.8, label=f"N({mu:.2f}%, {sigma:.2f}%)")

for s, color, label in [(1, "#e67e22", "±1σ"), (2, "#c0392b", "±2σ")]:
    ax.axvline(mu + s * sigma, color=color, linestyle="--", alpha=0.5, linewidth=1)
    ax.axvline(mu - s * sigma, color=color, linestyle="--", alpha=0.5, linewidth=1)

ax.axvline(mu, color="#2c3e50", linestyle="-", linewidth=1.5, label=f"均值 {mu:.2f}%")

up_pct = (returns > 0).sum() / len(returns) * 100
down_pct = (returns < 0).sum() / len(returns) * 100
stats_text = (
    f"均值: {mu:+.2f}%  |  标准差: {sigma:.2f}%\n"
    f"上涨占比: {up_pct:.1f}%  |  下跌占比: {down_pct:.1f}%\n"
    f"偏度: {returns.skew():.2f}  |  峰度: {returns.kurtosis():.2f}"
)
ax.text(0.02, 0.95, stats_text, transform=ax.transAxes, fontsize=10, va="top",
        bbox=dict(boxstyle="round,pad=0.5", fc="white", ec="#ddd", alpha=0.9))
ax.set_title("图 4  宏达股份(600331.SH)日涨跌幅分布", fontsize=13, fontweight="bold", pad=12)
ax.set_xlabel("日涨跌幅 (%)", fontsize=10)
ax.set_ylabel("概率密度", fontsize=10)
ax.legend(loc="upper right", fontsize=8)
plt.tight_layout()
fig.savefig("chart4_returns_dist.png")
plt.close(fig)

# ==================== Chart 5: Dashboard ====================
print("Generating chart 5...")
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 7), gridspec_kw={"height_ratios": [2, 1]})
fig.suptitle("图 5  宏达股份(600331.SH) 综合趋势仪表盘", fontsize=14, fontweight="bold", y=0.98)

ax1.plot(DF.index, DF["close"], color=COLOR_CLOSE, linewidth=1.5, alpha=0.9, label="收盘价")
ax1.plot(DF.index, DF["MA20"], color=COLOR_MA20, linewidth=1.5, alpha=0.8, label="MA20")
ax1.plot(DF.index, DF["MA60"], color=COLOR_MA60, linewidth=1.8, alpha=0.8, label="MA60", linestyle="--")
ax1.fill_between(DF.index, DF["low"], DF["high"], alpha=0.12, color=COLOR_CLOSE, label="日内波动区间")

ma20_vals, ma60_vals = DF["MA20"].values, DF["MA60"].values
for i in range(1, len(DF)):
    if pd.notna(ma20_vals[i]) and pd.notna(ma60_vals[i]) and pd.notna(ma20_vals[i-1]) and pd.notna(ma60_vals[i-1]):
        if ma20_vals[i-1] <= ma60_vals[i-1] and ma20_vals[i] > ma60_vals[i]:
            ax1.scatter(DF.index[i], DF["close"].iloc[i], marker="^", color=COLOR_UP, s=60, zorder=10)
        elif ma20_vals[i-1] >= ma60_vals[i-1] and ma20_vals[i] < ma60_vals[i]:
            ax1.scatter(DF.index[i], DF["close"].iloc[i], marker="v", color=COLOR_DOWN, s=60, zorder=10)

ax1.annotate(f'最高 ¥{DF["close"].max():.2f}', xy=(DF["close"].idxmax(), DF["close"].max()),
             xytext=(-60, 15), textcoords="offset points", fontsize=9, color=COLOR_UP, fontweight="bold",
             arrowprops=dict(arrowstyle="->", color=COLOR_UP, lw=1.3))
ax1.annotate(f'最低 ¥{DF["close"].min():.2f}', xy=(DF["close"].idxmin(), DF["close"].min()),
             xytext=(40, -20), textcoords="offset points", fontsize=9, color=COLOR_DOWN, fontweight="bold",
             arrowprops=dict(arrowstyle="->", color=COLOR_DOWN, lw=1.3))
ax1.set_ylabel("价格 (¥)", fontsize=10)
ax1.legend(loc="upper left", fontsize=7, ncol=4)
ax1.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
plt.setp(ax1.xaxis.get_majorticklabels(), rotation=30, ha="right")

ax2.bar(DF.index[DF["is_up"]], DF.loc[DF["is_up"], "vol_wan"], color=COLOR_UP, alpha=0.5, width=1.5, label="上涨")
ax2.bar(DF.index[~DF["is_up"]], DF.loc[~DF["is_up"], "vol_wan"], color=COLOR_DOWN, alpha=0.5, width=1.5, label="下跌")
DF["vol_ma20"] = DF["vol_wan"].rolling(20).mean()
ax2.plot(DF.index, DF["vol_ma20"], color="#2c3e50", linewidth=1.2, label="20日均量")
ax2.set_ylabel("成交量 (万手)", fontsize=10)
ax2.set_xlabel("日期", fontsize=10)
ax2.legend(loc="upper left", fontsize=7)
ax2.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
ax2.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
plt.setp(ax2.xaxis.get_majorticklabels(), rotation=30, ha="right")
plt.tight_layout()
fig.savefig("chart5_dashboard.png")
plt.close(fig)

print("All 5 charts exported successfully!")
