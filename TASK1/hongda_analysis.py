#!/usr/bin/env python3
"""宏达股份(600331.SH) 过去一年交易数据分析报告生成脚本"""

import json
import csv
from datetime import datetime

# 从 Tushare 获取的日线数据
raw_data = [
    {"ts_code": "600331.SH", "trade_date": "20260703", "open": 11.57, "high": 12.03, "low": 11.33, "close": 11.7, "pre_close": 11.32, "change": 0.38, "pct_chg": 3.3569, "vol": 736461.63, "amount": 859297.343},
    {"ts_code": "600331.SH", "trade_date": "20260702", "open": 10.87, "high": 11.63, "low": 10.71, "close": 11.32, "pre_close": 10.8, "change": 0.52, "pct_chg": 4.8148, "vol": 753155.52, "amount": 847663.469},
    {"ts_code": "600331.SH", "trade_date": "20260701", "open": 11.01, "high": 11.35, "low": 10.74, "close": 10.8, "pre_close": 10.99, "change": -0.19, "pct_chg": -1.7288, "vol": 423931.32, "amount": 466467.2},
    {"ts_code": "600331.SH", "trade_date": "20260630", "open": 10.82, "high": 11.1, "low": 10.61, "close": 10.99, "pre_close": 10.85, "change": 0.14, "pct_chg": 1.2903, "vol": 417825.27, "amount": 453227.421},
    {"ts_code": "600331.SH", "trade_date": "20260629", "open": 11.0, "high": 11.25, "low": 10.76, "close": 10.85, "pre_close": 11.05, "change": -0.2, "pct_chg": -1.81, "vol": 535253.01, "amount": 584883.85},
    {"ts_code": "600331.SH", "trade_date": "20260626", "open": 11.7, "high": 11.76, "low": 10.98, "close": 11.05, "pre_close": 11.77, "change": -0.72, "pct_chg": -6.1172, "vol": 579891.82, "amount": 650439.529},
    {"ts_code": "600331.SH", "trade_date": "20260625", "open": 11.41, "high": 12.06, "low": 11.11, "close": 11.77, "pre_close": 11.83, "change": -0.06, "pct_chg": -0.5072, "vol": 809645.11, "amount": 936656.119},
    {"ts_code": "600331.SH", "trade_date": "20260624", "open": 12.28, "high": 12.43, "low": 11.81, "close": 11.83, "pre_close": 12.28, "change": -0.45, "pct_chg": -3.6645, "vol": 614891.28, "amount": 740847.913},
    {"ts_code": "600331.SH", "trade_date": "20260623", "open": 13.08, "high": 13.08, "low": 12.24, "close": 12.28, "pre_close": 13.06, "change": -0.78, "pct_chg": -5.9724, "vol": 466709.68, "amount": 585177.311},
    {"ts_code": "600331.SH", "trade_date": "20260622", "open": 12.78, "high": 13.08, "low": 12.43, "close": 13.06, "pre_close": 12.8, "change": 0.26, "pct_chg": 2.0313, "vol": 525123.9, "amount": 669973.32},
    {"ts_code": "600331.SH", "trade_date": "20260618", "open": 12.91, "high": 13.55, "low": 12.74, "close": 12.8, "pre_close": 13.04, "change": -0.24, "pct_chg": -1.8405, "vol": 544174.69, "amount": 711411.834},
    {"ts_code": "600331.SH", "trade_date": "20260617", "open": 12.88, "high": 13.29, "low": 12.7, "close": 13.04, "pre_close": 12.92, "change": 0.12, "pct_chg": 0.9288, "vol": 358871.7, "amount": 467837.056},
    {"ts_code": "600331.SH", "trade_date": "20260616", "open": 13.39, "high": 13.43, "low": 12.9, "close": 12.92, "pre_close": 13.41, "change": -0.49, "pct_chg": -3.654, "vol": 475367.49, "amount": 621950.838},
    {"ts_code": "600331.SH", "trade_date": "20260615", "open": 13.67, "high": 13.84, "low": 13.13, "close": 13.41, "pre_close": 13.18, "change": 0.23, "pct_chg": 1.7451, "vol": 577156.24, "amount": 776033.67},
    {"ts_code": "600331.SH", "trade_date": "20260612", "open": 12.8, "high": 13.43, "low": 12.54, "close": 13.18, "pre_close": 12.66, "change": 0.52, "pct_chg": 4.1074, "vol": 643230.75, "amount": 840788.335},
    {"ts_code": "600331.SH", "trade_date": "20260611", "open": 12.41, "high": 12.76, "low": 12.21, "close": 12.66, "pre_close": 12.41, "change": 0.25, "pct_chg": 2.0145, "vol": 427351.57, "amount": 533118.305},
    {"ts_code": "600331.SH", "trade_date": "20260610", "open": 12.6, "high": 12.67, "low": 12.19, "close": 12.41, "pre_close": 12.53, "change": -0.12, "pct_chg": -0.9577, "vol": 411245.94, "amount": 510056.363},
    {"ts_code": "600331.SH", "trade_date": "20260609", "open": 12.95, "high": 13.0, "low": 12.16, "close": 12.53, "pre_close": 12.85, "change": -0.32, "pct_chg": -2.4903, "vol": 632053.26, "amount": 784764.527},
    {"ts_code": "600331.SH", "trade_date": "20260608", "open": 13.02, "high": 13.45, "low": 12.69, "close": 12.85, "pre_close": 13.91, "change": -1.06, "pct_chg": -7.6204, "vol": 659998.55, "amount": 860733.168},
    {"ts_code": "600331.SH", "trade_date": "20260605", "open": 14.41, "high": 14.61, "low": 13.8, "close": 13.91, "pre_close": 14.33, "change": -0.42, "pct_chg": -2.9309, "vol": 467574.84, "amount": 662919.539},
    {"ts_code": "600331.SH", "trade_date": "20260604", "open": 14.77, "high": 14.84, "low": 14.25, "close": 14.33, "pre_close": 14.91, "change": -0.58, "pct_chg": -3.89, "vol": 384712.69, "amount": 556810.242},
    {"ts_code": "600331.SH", "trade_date": "20260603", "open": 14.85, "high": 15.49, "low": 14.71, "close": 14.91, "pre_close": 14.85, "change": 0.06, "pct_chg": 0.404, "vol": 525818.22, "amount": 793540.965},
    {"ts_code": "600331.SH", "trade_date": "20260602", "open": 14.36, "high": 15.0, "low": 14.03, "close": 14.85, "pre_close": 14.16, "change": 0.69, "pct_chg": 4.8729, "vol": 578514.38, "amount": 844457.478},
    {"ts_code": "600331.SH", "trade_date": "20260601", "open": 14.37, "high": 14.5, "low": 14.1, "close": 14.16, "pre_close": 14.36, "change": -0.2, "pct_chg": -1.3928, "vol": 323406.83, "amount": 462017.757},
    {"ts_code": "600331.SH", "trade_date": "20260529", "open": 15.3, "high": 15.39, "low": 14.23, "close": 14.36, "pre_close": 14.99, "change": -0.63, "pct_chg": -4.2028, "vol": 468848.18, "amount": 685327.5},
    {"ts_code": "600331.SH", "trade_date": "20260528", "open": 14.96, "high": 15.1, "low": 14.56, "close": 14.99, "pre_close": 15.06, "change": -0.07, "pct_chg": -0.4648, "vol": 441579.73, "amount": 653213.092},
    {"ts_code": "600331.SH", "trade_date": "20260527", "open": 15.72, "high": 15.74, "low": 15.01, "close": 15.06, "pre_close": 15.74, "change": -0.68, "pct_chg": -4.3202, "vol": 411232.06, "amount": 628610.743},
    {"ts_code": "600331.SH", "trade_date": "20260526", "open": 15.2, "high": 15.85, "low": 14.95, "close": 15.74, "pre_close": 15.3, "change": 0.44, "pct_chg": 2.8758, "vol": 624025.78, "amount": 964672.732},
    {"ts_code": "600331.SH", "trade_date": "20260525", "open": 16.26, "high": 16.44, "low": 15.21, "close": 15.3, "pre_close": 16.06, "change": -0.76, "pct_chg": -4.7323, "vol": 610177.02, "amount": 952229.155},
    {"ts_code": "600331.SH", "trade_date": "20260522", "open": 15.81, "high": 16.29, "low": 15.53, "close": 16.06, "pre_close": 15.85, "change": 0.21, "pct_chg": 1.3249, "vol": 478780.64, "amount": 762802.65},
    {"ts_code": "600331.SH", "trade_date": "20260521", "open": 15.9, "high": 16.45, "low": 15.73, "close": 15.85, "pre_close": 15.8, "change": 0.05, "pct_chg": 0.3165, "vol": 591128.28, "amount": 948364.366},
    {"ts_code": "600331.SH", "trade_date": "20260520", "open": 15.52, "high": 15.87, "low": 15.3, "close": 15.8, "pre_close": 15.73, "change": 0.07, "pct_chg": 0.445, "vol": 490771.87, "amount": 764650.654},
    {"ts_code": "600331.SH", "trade_date": "20260519", "open": 16.1, "high": 16.1, "low": 15.39, "close": 15.73, "pre_close": 16.1, "change": -0.37, "pct_chg": -2.2981, "vol": 534031.84, "amount": 834018.18},
    {"ts_code": "600331.SH", "trade_date": "20260518", "open": 16.5, "high": 16.53, "low": 15.81, "close": 16.1, "pre_close": 16.76, "change": -0.66, "pct_chg": -3.9379, "vol": 727644.18, "amount": 1167959.745},
    {"ts_code": "600331.SH", "trade_date": "20260515", "open": 16.92, "high": 17.26, "low": 16.41, "close": 16.76, "pre_close": 17.0, "change": -0.24, "pct_chg": -1.4118, "vol": 635710.85, "amount": 1073082.898},
    {"ts_code": "600331.SH", "trade_date": "20260514", "open": 17.76, "high": 17.88, "low": 16.91, "close": 17.0, "pre_close": 17.82, "change": -0.82, "pct_chg": -4.6016, "vol": 713392.6, "amount": 1242289.815},
    {"ts_code": "600331.SH", "trade_date": "20260513", "open": 17.72, "high": 18.22, "low": 17.3, "close": 17.82, "pre_close": 17.53, "change": 0.29, "pct_chg": 1.6543, "vol": 725795.45, "amount": 1294509.104},
    {"ts_code": "600331.SH", "trade_date": "20260512", "open": 17.93, "high": 18.1, "low": 17.24, "close": 17.53, "pre_close": 17.71, "change": -0.18, "pct_chg": -1.0164, "vol": 608269.21, "amount": 1067169.757},
    {"ts_code": "600331.SH", "trade_date": "20260511", "open": 18.15, "high": 18.2, "low": 17.52, "close": 17.71, "pre_close": 18.28, "change": -0.57, "pct_chg": -3.1182, "vol": 759944.55, "amount": 1349695.421},
    {"ts_code": "600331.SH", "trade_date": "20260508", "open": 17.1, "high": 18.42, "low": 17.05, "close": 18.28, "pre_close": 17.3, "change": 0.98, "pct_chg": 5.6647, "vol": 846593.6, "amount": 1505470.122},
    {"ts_code": "600331.SH", "trade_date": "20260507", "open": 18.1, "high": 18.17, "low": 17.13, "close": 17.3, "pre_close": 17.99, "change": -0.69, "pct_chg": -3.8355, "vol": 877395.5, "amount": 1529667.591},
    {"ts_code": "600331.SH", "trade_date": "20260506", "open": 18.4, "high": 18.84, "low": 17.33, "close": 17.99, "pre_close": 18.14, "change": -0.15, "pct_chg": -0.8269, "vol": 878030.8, "amount": 1567380.691},
    {"ts_code": "600331.SH", "trade_date": "20260430", "open": 18.13, "high": 18.42, "low": 17.81, "close": 18.14, "pre_close": 18.34, "change": -0.2, "pct_chg": -1.0905, "vol": 667964.72, "amount": 1211067.042},
    {"ts_code": "600331.SH", "trade_date": "20260429", "open": 17.28, "high": 18.38, "low": 17.28, "close": 18.34, "pre_close": 17.28, "change": 1.06, "pct_chg": 6.1343, "vol": 844734.08, "amount": 1530397.191},
    {"ts_code": "600331.SH", "trade_date": "20260428", "open": 18.32, "high": 18.41, "low": 17.03, "close": 17.28, "pre_close": 18.41, "change": -1.13, "pct_chg": -6.138, "vol": 862811.79, "amount": 1513116.575},
    {"ts_code": "600331.SH", "trade_date": "20260427", "open": 18.08, "high": 18.76, "low": 18.08, "close": 18.41, "pre_close": 18.24, "change": 0.17, "pct_chg": 0.932, "vol": 594208.66, "amount": 1097822.471},
    {"ts_code": "600331.SH", "trade_date": "20260424", "open": 16.95, "high": 18.44, "low": 16.83, "close": 18.24, "pre_close": 16.93, "change": 1.31, "pct_chg": 7.7377, "vol": 894835.76, "amount": 1580212.65},
    {"ts_code": "600331.SH", "trade_date": "20260423", "open": 17.18, "high": 17.21, "low": 16.55, "close": 16.93, "pre_close": 17.14, "change": -0.21, "pct_chg": -1.2252, "vol": 556304.77, "amount": 938159.03},
    {"ts_code": "600331.SH", "trade_date": "20260422", "open": 17.24, "high": 17.42, "low": 17.0, "close": 17.14, "pre_close": 17.31, "change": -0.17, "pct_chg": -0.9821, "vol": 506330.21, "amount": 870491.594},
    {"ts_code": "600331.SH", "trade_date": "20260421", "open": 17.14, "high": 17.48, "low": 16.5, "close": 17.31, "pre_close": 17.13, "change": 0.18, "pct_chg": 1.0508, "vol": 537337.24, "amount": 916214.608},
    {"ts_code": "600331.SH", "trade_date": "20260420", "open": 16.59, "high": 17.4, "low": 16.55, "close": 17.13, "pre_close": 16.59, "change": 0.54, "pct_chg": 3.255, "vol": 620075.22, "amount": 1061302.308},
    {"ts_code": "600331.SH", "trade_date": "20260417", "open": 16.44, "high": 16.87, "low": 16.4, "close": 16.59, "pre_close": 16.43, "change": 0.16, "pct_chg": 0.9738, "vol": 521902.13, "amount": 867594.2},
    {"ts_code": "600331.SH", "trade_date": "20260416", "open": 15.66, "high": 16.64, "low": 15.61, "close": 16.43, "pre_close": 15.65, "change": 0.78, "pct_chg": 4.984, "vol": 664092.69, "amount": 1080200.313},
    {"ts_code": "600331.SH", "trade_date": "20260415", "open": 15.81, "high": 15.97, "low": 15.53, "close": 15.65, "pre_close": 15.61, "change": 0.04, "pct_chg": 0.2562, "vol": 448417.68, "amount": 704216.078},
    {"ts_code": "600331.SH", "trade_date": "20260414", "open": 15.57, "high": 15.84, "low": 15.22, "close": 15.61, "pre_close": 15.19, "change": 0.42, "pct_chg": 2.765, "vol": 637196.92, "amount": 987637.328},
    {"ts_code": "600331.SH", "trade_date": "20260413", "open": 16.0, "high": 16.0, "low": 15.0, "close": 15.19, "pre_close": 16.08, "change": -0.89, "pct_chg": -5.5348, "vol": 918671.24, "amount": 1405704.263},
    {"ts_code": "600331.SH", "trade_date": "20260410", "open": 16.6, "high": 16.72, "low": 16.01, "close": 16.08, "pre_close": 16.56, "change": -0.48, "pct_chg": -2.8986, "vol": 677388.98, "amount": 1107827.745},
    {"ts_code": "600331.SH", "trade_date": "20260409", "open": 15.64, "high": 16.94, "low": 15.45, "close": 16.56, "pre_close": 15.88, "change": 0.68, "pct_chg": 4.2821, "vol": 899252.91, "amount": 1473232.74},
    {"ts_code": "600331.SH", "trade_date": "20260408", "open": 15.4, "high": 15.97, "low": 15.39, "close": 15.88, "pre_close": 14.85, "change": 1.03, "pct_chg": 6.936, "vol": 763650.96, "amount": 1197346.648},
    {"ts_code": "600331.SH", "trade_date": "20260407", "open": 14.88, "high": 15.04, "low": 14.67, "close": 14.85, "pre_close": 14.86, "change": -0.01, "pct_chg": -0.0673, "vol": 381449.3, "amount": 567157.262},
    {"ts_code": "600331.SH", "trade_date": "20260403", "open": 14.54, "high": 15.28, "low": 14.31, "close": 14.86, "pre_close": 14.42, "change": 0.44, "pct_chg": 3.0513, "vol": 656567.0, "amount": 975745.208},
    {"ts_code": "600331.SH", "trade_date": "20260402", "open": 14.63, "high": 14.78, "low": 14.25, "close": 14.42, "pre_close": 14.63, "change": -0.21, "pct_chg": -1.4354, "vol": 504300.91, "amount": 732526.929},
    {"ts_code": "600331.SH", "trade_date": "20260401", "open": 15.1, "high": 15.15, "low": 14.5, "close": 14.63, "pre_close": 14.68, "change": -0.05, "pct_chg": -0.3406, "vol": 614197.0, "amount": 906155.039},
    {"ts_code": "600331.SH", "trade_date": "20260331", "open": 14.54, "high": 15.06, "low": 14.39, "close": 14.68, "pre_close": 14.33, "change": 0.35, "pct_chg": 2.4424, "vol": 786534.0, "amount": 1157378.664},
    {"ts_code": "600331.SH", "trade_date": "20260330", "open": 14.14, "high": 14.38, "low": 13.83, "close": 14.33, "pre_close": 14.32, "change": 0.01, "pct_chg": 0.0698, "vol": 469579.25, "amount": 662082.844},
    {"ts_code": "600331.SH", "trade_date": "20260327", "open": 13.93, "high": 14.55, "low": 13.81, "close": 14.32, "pre_close": 14.1, "change": 0.22, "pct_chg": 1.5603, "vol": 509476.9, "amount": 726642.716},
    {"ts_code": "600331.SH", "trade_date": "20260326", "open": 14.52, "high": 14.54, "low": 14.0, "close": 14.1, "pre_close": 14.46, "change": -0.36, "pct_chg": -2.4896, "vol": 551010.19, "amount": 782448.255},
    {"ts_code": "600331.SH", "trade_date": "20260325", "open": 14.9, "high": 15.08, "low": 14.31, "close": 14.46, "pre_close": 14.59, "change": -0.13, "pct_chg": -0.891, "vol": 956585.04, "amount": 1406294.248},
    {"ts_code": "600331.SH", "trade_date": "20260324", "open": 14.25, "high": 14.63, "low": 13.74, "close": 14.59, "pre_close": 13.82, "change": 0.77, "pct_chg": 5.5716, "vol": 1120707.22, "amount": 1593332.235},
    {"ts_code": "600331.SH", "trade_date": "20260323", "open": 14.82, "high": 14.99, "low": 13.82, "close": 13.82, "pre_close": 15.36, "change": -1.54, "pct_chg": -10.026, "vol": 1355929.21, "amount": 1931451.244},
    {"ts_code": "600331.SH", "trade_date": "20260320", "open": 16.36, "high": 16.37, "low": 15.3, "close": 15.36, "pre_close": 16.1, "change": -0.74, "pct_chg": -4.5963, "vol": 753744.61, "amount": 1187178.883},
    {"ts_code": "600331.SH", "trade_date": "20260319", "open": 16.63, "high": 16.89, "low": 15.86, "close": 16.1, "pre_close": 17.09, "change": -0.99, "pct_chg": -5.7929, "vol": 892165.84, "amount": 1448979.736},
    {"ts_code": "600331.SH", "trade_date": "20260318", "open": 16.65, "high": 17.15, "low": 16.4, "close": 17.09, "pre_close": 16.65, "change": 0.44, "pct_chg": 2.6426, "vol": 481500.59, "amount": 810080.93},
    {"ts_code": "600331.SH", "trade_date": "20260317", "open": 16.59, "high": 17.12, "low": 16.51, "close": 16.65, "pre_close": 16.55, "change": 0.1, "pct_chg": 0.6042, "vol": 688400.85, "amount": 1151558.486},
    {"ts_code": "600331.SH", "trade_date": "20260316", "open": 17.5, "high": 17.55, "low": 16.1, "close": 16.55, "pre_close": 17.57, "change": -1.02, "pct_chg": -5.8054, "vol": 1334441.15, "amount": 2220918.985},
    {"ts_code": "600331.SH", "trade_date": "20260313", "open": 18.16, "high": 18.45, "low": 17.57, "close": 17.57, "pre_close": 18.24, "change": -0.67, "pct_chg": -3.6732, "vol": 557532.73, "amount": 999723.92},
    {"ts_code": "600331.SH", "trade_date": "20260312", "open": 17.92, "high": 18.27, "low": 17.69, "close": 18.24, "pre_close": 17.92, "change": 0.32, "pct_chg": 1.7857, "vol": 576733.89, "amount": 1034676.032},
    {"ts_code": "600331.SH", "trade_date": "20260311", "open": 18.64, "high": 18.85, "low": 17.9, "close": 17.92, "pre_close": 18.63, "change": -0.71, "pct_chg": -3.8111, "vol": 599618.47, "amount": 1096448.179},
    {"ts_code": "600331.SH", "trade_date": "20260310", "open": 18.5, "high": 18.87, "low": 18.26, "close": 18.63, "pre_close": 18.26, "change": 0.37, "pct_chg": 2.0263, "vol": 554099.59, "amount": 1027687.855},
    {"ts_code": "600331.SH", "trade_date": "20260309", "open": 18.65, "high": 18.65, "low": 17.4, "close": 18.26, "pre_close": 19.25, "change": -0.99, "pct_chg": -5.1429, "vol": 973572.53, "amount": 1747222.842},
    {"ts_code": "600331.SH", "trade_date": "20260306", "open": 19.01, "high": 19.4, "low": 18.38, "close": 19.25, "pre_close": 19.18, "change": 0.07, "pct_chg": 0.365, "vol": 832021.42, "amount": 1575393.775},
    {"ts_code": "600331.SH", "trade_date": "20260305", "open": 20.5, "high": 20.66, "low": 18.87, "close": 19.18, "pre_close": 19.93, "change": -0.75, "pct_chg": -3.7632, "vol": 1071784.28, "amount": 2088323.423},
    {"ts_code": "600331.SH", "trade_date": "20260304", "open": 19.8, "high": 21.23, "low": 19.72, "close": 19.93, "pre_close": 20.66, "change": -0.73, "pct_chg": -3.5334, "vol": 1032858.82, "amount": 2100012.762},
    {"ts_code": "600331.SH", "trade_date": "20260303", "open": 21.64, "high": 22.78, "low": 20.59, "close": 20.66, "pre_close": 21.64, "change": -0.98, "pct_chg": -4.5287, "vol": 1294220.65, "amount": 2784536.434},
    {"ts_code": "600331.SH", "trade_date": "20260302", "open": 19.89, "high": 21.7, "low": 19.87, "close": 21.64, "pre_close": 19.91, "change": 1.73, "pct_chg": 8.6891, "vol": 930211.72, "amount": 1946185.92},
    {"ts_code": "600331.SH", "trade_date": "20260227", "open": 19.39, "high": 19.95, "low": 19.17, "close": 19.91, "pre_close": 19.41, "change": 0.5, "pct_chg": 2.576, "vol": 790020.55, "amount": 1545737.471},
    {"ts_code": "600331.SH", "trade_date": "20260226", "open": 19.5, "high": 19.79, "low": 19.27, "close": 19.41, "pre_close": 19.47, "change": -0.06, "pct_chg": -0.3082, "vol": 648462.22, "amount": 1264388.979},
    {"ts_code": "600331.SH", "trade_date": "20260225", "open": 18.71, "high": 20.0, "low": 18.68, "close": 19.47, "pre_close": 18.62, "change": 0.85, "pct_chg": 4.565, "vol": 1021563.07, "amount": 1981982.195},
    {"ts_code": "600331.SH", "trade_date": "20260224", "open": 17.87, "high": 18.72, "low": 17.5, "close": 18.62, "pre_close": 17.43, "change": 1.19, "pct_chg": 6.8273, "vol": 698624.65, "amount": 1277481.299},
    {"ts_code": "600331.SH", "trade_date": "20260213", "open": 17.17, "high": 18.2, "low": 17.17, "close": 17.43, "pre_close": 17.68, "change": -0.25, "pct_chg": -1.414, "vol": 602626.68, "amount": 1061197.255},
    {"ts_code": "600331.SH", "trade_date": "20260212", "open": 16.84, "high": 17.96, "low": 16.81, "close": 17.68, "pre_close": 16.84, "change": 0.84, "pct_chg": 4.9881, "vol": 699007.64, "amount": 1224320.379},
    {"ts_code": "600331.SH", "trade_date": "20260211", "open": 16.78, "high": 17.25, "low": 16.75, "close": 16.84, "pre_close": 16.65, "change": 0.19, "pct_chg": 1.1411, "vol": 529897.16, "amount": 898866.916},
    {"ts_code": "600331.SH", "trade_date": "20260210", "open": 17.26, "high": 17.26, "low": 16.51, "close": 16.65, "pre_close": 17.17, "change": -0.52, "pct_chg": -3.0285, "vol": 747685.53, "amount": 1257755.467},
    {"ts_code": "600331.SH", "trade_date": "20260209", "open": 17.79, "high": 17.96, "low": 17.02, "close": 17.17, "pre_close": 17.45, "change": -0.28, "pct_chg": -1.6046, "vol": 764338.46, "amount": 1324194.348},
    {"ts_code": "600331.SH", "trade_date": "20260206", "open": 15.5, "high": 17.79, "low": 15.46, "close": 17.45, "pre_close": 16.33, "change": 1.12, "pct_chg": 6.8585, "vol": 1151453.79, "amount": 1954438.988},
    {"ts_code": "600331.SH", "trade_date": "20260205", "open": 16.03, "high": 16.79, "low": 15.74, "close": 16.33, "pre_close": 16.43, "change": -0.1, "pct_chg": -0.6086, "vol": 848557.99, "amount": 1377836.376},
    {"ts_code": "600331.SH", "trade_date": "20260204", "open": 16.25, "high": 16.55, "low": 15.9, "close": 16.43, "pre_close": 15.97, "change": 0.46, "pct_chg": 2.8804, "vol": 761827.78, "amount": 1236334.461},
    {"ts_code": "600331.SH", "trade_date": "20260203", "open": 14.76, "high": 16.03, "low": 14.63, "close": 15.97, "pre_close": 14.63, "change": 1.34, "pct_chg": 9.1593, "vol": 1139737.91, "amount": 1743566.258},
    {"ts_code": "600331.SH", "trade_date": "20260202", "open": 15.35, "high": 15.36, "low": 14.63, "close": 14.63, "pre_close": 16.26, "change": -1.63, "pct_chg": -10.0246, "vol": 1270848.81, "amount": 1886448.592},
    {"ts_code": "600331.SH", "trade_date": "20260130", "open": 14.71, "high": 16.67, "low": 14.24, "close": 16.26, "pre_close": 15.15, "change": 1.11, "pct_chg": 7.3267, "vol": 1781572.31, "amount": 2708828.05},
    {"ts_code": "600331.SH", "trade_date": "20260129", "open": 15.45, "high": 15.91, "low": 14.65, "close": 15.15, "pre_close": 15.31, "change": -0.16, "pct_chg": -1.0451, "vol": 1090234.33, "amount": 1655746.544},
    {"ts_code": "600331.SH", "trade_date": "20260128", "open": 14.92, "high": 15.45, "low": 14.7, "close": 15.31, "pre_close": 14.9, "change": 0.41, "pct_chg": 2.7517, "vol": 840088.02, "amount": 1268893.11},
    {"ts_code": "600331.SH", "trade_date": "20260127", "open": 14.59, "high": 15.19, "low": 14.42, "close": 14.9, "pre_close": 14.73, "change": 0.17, "pct_chg": 1.1541, "vol": 910334.62, "amount": 1349459.264},
    {"ts_code": "600331.SH", "trade_date": "20260126", "open": 14.49, "high": 14.94, "low": 14.36, "close": 14.73, "pre_close": 14.49, "change": 0.24, "pct_chg": 1.6563, "vol": 972060.04, "amount": 1422703.459},
    {"ts_code": "600331.SH", "trade_date": "20260123", "open": 14.1, "high": 14.75, "low": 14.07, "close": 14.49, "pre_close": 13.78, "change": 0.71, "pct_chg": 5.1524, "vol": 855750.25, "amount": 1237474.873},
    {"ts_code": "600331.SH", "trade_date": "20260122", "open": 13.59, "high": 13.91, "low": 13.35, "close": 13.78, "pre_close": 13.56, "change": 0.22, "pct_chg": 1.6224, "vol": 572879.42, "amount": 779584.53},
    {"ts_code": "600331.SH", "trade_date": "20260121", "open": 13.39, "high": 13.8, "low": 13.11, "close": 13.56, "pre_close": 13.32, "change": 0.24, "pct_chg": 1.8018, "vol": 616673.52, "amount": 833682.254},
    {"ts_code": "600331.SH", "trade_date": "20260120", "open": 13.52, "high": 13.72, "low": 12.97, "close": 13.32, "pre_close": 13.44, "change": -0.12, "pct_chg": -0.8929, "vol": 542119.0, "amount": 719499.624},
    {"ts_code": "600331.SH", "trade_date": "20260119", "open": 13.3, "high": 13.75, "low": 13.22, "close": 13.44, "pre_close": 13.36, "change": 0.08, "pct_chg": 0.5988, "vol": 631053.22, "amount": 851181.152},
    {"ts_code": "600331.SH", "trade_date": "20260116", "open": 13.8, "high": 14.19, "low": 13.27, "close": 13.36, "pre_close": 13.77, "change": -0.41, "pct_chg": -2.9775, "vol": 805734.47, "amount": 1101067.915},
    {"ts_code": "600331.SH", "trade_date": "20260115", "open": 13.0, "high": 14.23, "low": 12.87, "close": 13.77, "pre_close": 12.96, "change": 0.81, "pct_chg": 6.25, "vol": 1195833.88, "amount": 1634446.451},
    {"ts_code": "600331.SH", "trade_date": "20260114", "open": 12.6, "high": 13.07, "low": 12.54, "close": 12.96, "pre_close": 12.6, "change": 0.36, "pct_chg": 2.8571, "vol": 776008.93, "amount": 994372.911},
    {"ts_code": "600331.SH", "trade_date": "20260113", "open": 12.6, "high": 12.79, "low": 12.45, "close": 12.6, "pre_close": 12.5, "change": 0.1, "pct_chg": 0.8, "vol": 662746.36, "amount": 837824.798},
    {"ts_code": "600331.SH", "trade_date": "20260112", "open": 12.83, "high": 12.93, "low": 12.28, "close": 12.5, "pre_close": 12.63, "change": -0.13, "pct_chg": -1.0293, "vol": 851949.1, "amount": 1065510.422},
    {"ts_code": "600331.SH", "trade_date": "20260109", "open": 12.43, "high": 12.72, "low": 12.41, "close": 12.63, "pre_close": 12.45, "change": 0.18, "pct_chg": 1.4458, "vol": 604766.4, "amount": 762217.027},
    {"ts_code": "600331.SH", "trade_date": "20260108", "open": 12.81, "high": 13.0, "low": 12.38, "close": 12.45, "pre_close": 12.97, "change": -0.52, "pct_chg": -4.0093, "vol": 851808.88, "amount": 1078481.335},
    {"ts_code": "600331.SH", "trade_date": "20260107", "open": 13.25, "high": 13.42, "low": 12.96, "close": 12.97, "pre_close": 13.37, "change": -0.4, "pct_chg": -2.9918, "vol": 690882.83, "amount": 906387.33},
    {"ts_code": "600331.SH", "trade_date": "20260106", "open": 13.2, "high": 13.57, "low": 13.14, "close": 13.37, "pre_close": 13.2, "change": 0.17, "pct_chg": 1.2879, "vol": 728673.69, "amount": 972799.683},
    {"ts_code": "600331.SH", "trade_date": "20260105", "open": 12.9, "high": 13.25, "low": 12.85, "close": 13.2, "pre_close": 12.79, "change": 0.41, "pct_chg": 3.2056, "vol": 826825.17, "amount": 1080180.299},
    {"ts_code": "600331.SH", "trade_date": "20251231", "open": 12.75, "high": 13.08, "low": 12.61, "close": 12.79, "pre_close": 12.79, "change": 0.0, "pct_chg": 0.0, "vol": 533219.8, "amount": 684683.698},
    {"ts_code": "600331.SH", "trade_date": "20251230", "open": 12.32, "high": 13.05, "low": 12.32, "close": 12.79, "pre_close": 12.65, "change": 0.14, "pct_chg": 1.1067, "vol": 686242.23, "amount": 876448.976},
    {"ts_code": "600331.SH", "trade_date": "20251229", "open": 12.98, "high": 13.09, "low": 12.26, "close": 12.65, "pre_close": 12.75, "change": -0.1, "pct_chg": -0.7843, "vol": 716705.55, "amount": 907427.963},
    {"ts_code": "600331.SH", "trade_date": "20251226", "open": 12.54, "high": 12.87, "low": 12.37, "close": 12.75, "pre_close": 12.42, "change": 0.33, "pct_chg": 2.657, "vol": 645358.57, "amount": 816959.765},
    {"ts_code": "600331.SH", "trade_date": "20251225", "open": 12.2, "high": 12.6, "low": 11.93, "close": 12.42, "pre_close": 12.17, "change": 0.25, "pct_chg": 2.0542, "vol": 593010.27, "amount": 732320.84},
    {"ts_code": "600331.SH", "trade_date": "20251224", "open": 12.6, "high": 12.6, "low": 12.05, "close": 12.17, "pre_close": 12.59, "change": -0.42, "pct_chg": -3.336, "vol": 767880.94, "amount": 941882.391},
    {"ts_code": "600331.SH", "trade_date": "20251223", "open": 12.27, "high": 12.76, "low": 12.21, "close": 12.59, "pre_close": 12.21, "change": 0.38, "pct_chg": 3.1122, "vol": 854955.32, "amount": 1073085.843},
    {"ts_code": "600331.SH", "trade_date": "20251222", "open": 11.6, "high": 12.43, "low": 11.59, "close": 12.21, "pre_close": 11.59, "change": 0.62, "pct_chg": 5.3494, "vol": 940777.31, "amount": 1137035.457},
    {"ts_code": "600331.SH", "trade_date": "20251219", "open": 11.53, "high": 11.65, "low": 11.14, "close": 11.59, "pre_close": 11.51, "change": 0.08, "pct_chg": 0.695, "vol": 625366.38, "amount": 712736.441},
    {"ts_code": "600331.SH", "trade_date": "20251218", "open": 11.03, "high": 11.8, "low": 10.99, "close": 11.51, "pre_close": 11.04, "change": 0.47, "pct_chg": 4.2572, "vol": 1012972.0, "amount": 1156153.785},
    {"ts_code": "600331.SH", "trade_date": "20251217", "open": 10.87, "high": 11.09, "low": 10.8, "close": 11.04, "pre_close": 10.91, "change": 0.13, "pct_chg": 1.1916, "vol": 477916.29, "amount": 524254.61},
    {"ts_code": "600331.SH", "trade_date": "20251216", "open": 11.03, "high": 11.12, "low": 10.89, "close": 10.91, "pre_close": 11.07, "change": -0.16, "pct_chg": -1.4453, "vol": 422186.0, "amount": 462999.352},
    {"ts_code": "600331.SH", "trade_date": "20251215", "open": 10.6, "high": 11.26, "low": 10.59, "close": 11.07, "pre_close": 10.7, "change": 0.37, "pct_chg": 3.4579, "vol": 979456.82, "amount": 1083816.086},
    {"ts_code": "600331.SH", "trade_date": "20251212", "open": 10.87, "high": 10.9, "low": 10.61, "close": 10.7, "pre_close": 10.73, "change": -0.03, "pct_chg": -0.2796, "vol": 458368.74, "amount": 492726.71},
    {"ts_code": "600331.SH", "trade_date": "20251211", "open": 10.8, "high": 10.99, "low": 10.7, "close": 10.73, "pre_close": 10.7, "change": 0.03, "pct_chg": 0.2804, "vol": 377036.25, "amount": 408040.246},
    {"ts_code": "600331.SH", "trade_date": "20251210", "open": 10.91, "high": 10.96, "low": 10.62, "close": 10.7, "pre_close": 10.91, "change": -0.21, "pct_chg": -1.9248, "vol": 413409.37, "amount": 443755.558},
    {"ts_code": "600331.SH", "trade_date": "20251209", "open": 11.06, "high": 11.23, "low": 10.81, "close": 10.91, "pre_close": 11.06, "change": -0.15, "pct_chg": -1.3562, "vol": 544439.63, "amount": 598382.763},
    {"ts_code": "600331.SH", "trade_date": "20251208", "open": 11.16, "high": 11.22, "low": 10.98, "close": 11.06, "pre_close": 11.23, "change": -0.17, "pct_chg": -1.5138, "vol": 544675.44, "amount": 602818.589},
    {"ts_code": "600331.SH", "trade_date": "20251205", "open": 10.96, "high": 11.3, "low": 10.9, "close": 11.23, "pre_close": 10.91, "change": 0.32, "pct_chg": 2.9331, "vol": 731142.49, "amount": 812646.077},
    {"ts_code": "600331.SH", "trade_date": "20251204", "open": 11.16, "high": 11.28, "low": 10.87, "close": 10.91, "pre_close": 10.91, "change": 0.0, "pct_chg": 0.0, "vol": 571956.02, "amount": 630524.126},
    {"ts_code": "600331.SH", "trade_date": "20251203", "open": 10.86, "high": 11.13, "low": 10.86, "close": 10.91, "pre_close": 10.86, "change": 0.05, "pct_chg": 0.4604, "vol": 447142.47, "amount": 491793.255},
    {"ts_code": "600331.SH", "trade_date": "20251202", "open": 11.16, "high": 11.18, "low": 10.81, "close": 10.86, "pre_close": 11.16, "change": -0.3, "pct_chg": -2.6882, "vol": 335013.14, "amount": 365039.637},
    {"ts_code": "600331.SH", "trade_date": "20251201", "open": 11.3, "high": 11.43, "low": 11.09, "close": 11.16, "pre_close": 11.0, "change": 0.16, "pct_chg": 1.4545, "vol": 525294.63, "amount": 588299.489},
    {"ts_code": "600331.SH", "trade_date": "20251128", "open": 10.72, "high": 11.09, "low": 10.71, "close": 11.0, "pre_close": 10.73, "change": 0.27, "pct_chg": 2.5163, "vol": 477329.55, "amount": 522673.531},
    {"ts_code": "600331.SH", "trade_date": "20251127", "open": 10.89, "high": 11.11, "low": 10.72, "close": 10.73, "pre_close": 10.84, "change": -0.11, "pct_chg": -1.0148, "vol": 456458.7, "amount": 497786.244},
    {"ts_code": "600331.SH", "trade_date": "20251126", "open": 10.75, "high": 11.27, "low": 10.71, "close": 10.84, "pre_close": 10.81, "change": 0.03, "pct_chg": 0.2775, "vol": 602119.85, "amount": 660070.369},
    {"ts_code": "600331.SH", "trade_date": "20251125", "open": 10.69, "high": 10.93, "low": 10.54, "close": 10.81, "pre_close": 10.57, "change": 0.24, "pct_chg": 2.2706, "vol": 508655.01, "amount": 548262.285},
    {"ts_code": "600331.SH", "trade_date": "20251124", "open": 11.16, "high": 11.25, "low": 10.3, "close": 10.57, "pre_close": 11.05, "change": -0.48, "pct_chg": -4.3439, "vol": 854249.04, "amount": 911050.257},
    {"ts_code": "600331.SH", "trade_date": "20251121", "open": 11.72, "high": 11.98, "low": 10.99, "close": 11.05, "pre_close": 11.96, "change": -0.91, "pct_chg": -7.6087, "vol": 1041329.77, "amount": 1180403.242},
    {"ts_code": "600331.SH", "trade_date": "20251120", "open": 11.1, "high": 12.2, "low": 11.1, "close": 11.96, "pre_close": 11.09, "change": 0.87, "pct_chg": 7.8449, "vol": 1380525.87, "amount": 1645140.983},
    {"ts_code": "600331.SH", "trade_date": "20251119", "open": 10.94, "high": 11.15, "low": 10.75, "close": 11.09, "pre_close": 10.98, "change": 0.11, "pct_chg": 1.0018, "vol": 455706.69, "amount": 499359.211},
    {"ts_code": "600331.SH", "trade_date": "20251118", "open": 10.86, "high": 11.15, "low": 10.79, "close": 10.98, "pre_close": 10.93, "change": 0.05, "pct_chg": 0.4575, "vol": 503463.06, "amount": 552185.592},
    {"ts_code": "600331.SH", "trade_date": "20251117", "open": 10.76, "high": 11.11, "low": 10.72, "close": 10.93, "pre_close": 10.82, "change": 0.11, "pct_chg": 1.0166, "vol": 415041.95, "amount": 453370.773},
    {"ts_code": "600331.SH", "trade_date": "20251114", "open": 10.94, "high": 11.03, "low": 10.82, "close": 10.82, "pre_close": 11.02, "change": -0.2, "pct_chg": -1.8149, "vol": 269668.81, "amount": 293820.024},
    {"ts_code": "600331.SH", "trade_date": "20251113", "open": 10.85, "high": 11.17, "low": 10.85, "close": 11.02, "pre_close": 10.89, "change": 0.13, "pct_chg": 1.1938, "vol": 459655.31, "amount": 507406.283},
    {"ts_code": "600331.SH", "trade_date": "20251112", "open": 10.87, "high": 10.99, "low": 10.7, "close": 10.89, "pre_close": 10.92, "change": -0.03, "pct_chg": -0.2747, "vol": 211889.62, "amount": 229575.753},
    {"ts_code": "600331.SH", "trade_date": "20251111", "open": 10.84, "high": 11.11, "low": 10.8, "close": 10.92, "pre_close": 10.8, "change": 0.12, "pct_chg": 1.1111, "vol": 371596.1, "amount": 407170.514},
    {"ts_code": "600331.SH", "trade_date": "20251110", "open": 10.9, "high": 11.25, "low": 10.74, "close": 10.8, "pre_close": 10.92, "change": -0.12, "pct_chg": -1.0989, "vol": 412283.44, "amount": 451561.345},
    {"ts_code": "600331.SH", "trade_date": "20251107", "open": 10.64, "high": 10.99, "low": 10.53, "close": 10.92, "pre_close": 10.65, "change": 0.27, "pct_chg": 2.5352, "vol": 432142.79, "amount": 467389.143},
    {"ts_code": "600331.SH", "trade_date": "20251106", "open": 10.5, "high": 10.75, "low": 10.38, "close": 10.65, "pre_close": 10.48, "change": 0.17, "pct_chg": 1.6221, "vol": 377860.3, "amount": 401294.626},
    {"ts_code": "600331.SH", "trade_date": "20251105", "open": 10.11, "high": 10.5, "low": 10.1, "close": 10.48, "pre_close": 10.34, "change": 0.14, "pct_chg": 1.354, "vol": 384845.06, "amount": 395514.22},
    {"ts_code": "600331.SH", "trade_date": "20251104", "open": 10.7, "high": 10.72, "low": 10.28, "close": 10.34, "pre_close": 10.74, "change": -0.4, "pct_chg": -3.7244, "vol": 385768.01, "amount": 402953.062},
    {"ts_code": "600331.SH", "trade_date": "20251103", "open": 10.91, "high": 10.92, "low": 10.46, "close": 10.74, "pre_close": 10.92, "change": -0.18, "pct_chg": -1.6484, "vol": 421080.2, "amount": 448875.84},
    {"ts_code": "600331.SH", "trade_date": "20251031", "open": 11.0, "high": 11.22, "low": 10.9, "close": 10.92, "pre_close": 11.0, "change": -0.08, "pct_chg": -0.7273, "vol": 411803.02, "amount": 453658.957},
    {"ts_code": "600331.SH", "trade_date": "20251030", "open": 10.88, "high": 11.14, "low": 10.77, "close": 11.0, "pre_close": 10.92, "change": 0.08, "pct_chg": 0.7326, "vol": 518809.9, "amount": 569423.427},
    {"ts_code": "600331.SH", "trade_date": "20251029", "open": 10.34, "high": 10.97, "low": 10.33, "close": 10.92, "pre_close": 10.44, "change": 0.48, "pct_chg": 4.5977, "vol": 633432.6, "amount": 684838.262},
    {"ts_code": "600331.SH", "trade_date": "20251028", "open": 10.39, "high": 10.61, "low": 10.25, "close": 10.44, "pre_close": 10.42, "change": 0.02, "pct_chg": 0.1919, "vol": 383222.05, "amount": 401352.829},
    {"ts_code": "600331.SH", "trade_date": "20251027", "open": 10.31, "high": 10.57, "low": 10.07, "close": 10.42, "pre_close": 10.25, "change": 0.17, "pct_chg": 1.6585, "vol": 457174.12, "amount": 474925.498},
    {"ts_code": "600331.SH", "trade_date": "20251024", "open": 10.24, "high": 10.37, "low": 10.12, "close": 10.25, "pre_close": 10.19, "change": 0.06, "pct_chg": 0.5888, "vol": 293377.34, "amount": 300068.905},
    {"ts_code": "600331.SH", "trade_date": "20251023", "open": 10.03, "high": 10.31, "low": 9.9, "close": 10.19, "pre_close": 9.98, "change": 0.21, "pct_chg": 2.1042, "vol": 415781.6, "amount": 419948.881},
    {"ts_code": "600331.SH", "trade_date": "20251022", "open": 9.86, "high": 10.17, "low": 9.73, "close": 9.98, "pre_close": 9.93, "change": 0.05, "pct_chg": 0.5035, "vol": 292379.18, "amount": 292704.474},
    {"ts_code": "600331.SH", "trade_date": "20251021", "open": 10.06, "high": 10.1, "low": 9.88, "close": 9.93, "pre_close": 10.06, "change": -0.13, "pct_chg": -1.2922, "vol": 328481.68, "amount": 326588.683},
    {"ts_code": "600331.SH", "trade_date": "20251020", "open": 9.98, "high": 10.2, "low": 9.86, "close": 10.06, "pre_close": 9.89, "change": 0.17, "pct_chg": 1.7189, "vol": 281649.02, "amount": 282865.959},
    {"ts_code": "600331.SH", "trade_date": "20251017", "open": 10.13, "high": 10.29, "low": 9.84, "close": 9.89, "pre_close": 10.12, "change": -0.23, "pct_chg": -2.2727, "vol": 334337.43, "amount": 333870.145},
    {"ts_code": "600331.SH", "trade_date": "20251016", "open": 10.31, "high": 10.36, "low": 10.01, "close": 10.12, "pre_close": 10.33, "change": -0.21, "pct_chg": -2.0329, "vol": 325821.95, "amount": 331466.381},
    {"ts_code": "600331.SH", "trade_date": "20251015", "open": 10.21, "high": 10.42, "low": 10.18, "close": 10.33, "pre_close": 10.21, "change": 0.12, "pct_chg": 1.1753, "vol": 281141.98, "amount": 289180.794},
    {"ts_code": "600331.SH", "trade_date": "20251014", "open": 10.71, "high": 10.78, "low": 10.13, "close": 10.21, "pre_close": 10.41, "change": -0.2, "pct_chg": -1.9212, "vol": 452799.34, "amount": 469652.108},
    {"ts_code": "600331.SH", "trade_date": "20251013", "open": 10.11, "high": 10.62, "low": 10.1, "close": 10.41, "pre_close": 10.76, "change": -0.35, "pct_chg": -3.2528, "vol": 547249.32, "amount": 567666.004},
    {"ts_code": "600331.SH", "trade_date": "20251010", "open": 10.88, "high": 10.97, "low": 10.7, "close": 10.76, "pre_close": 10.93, "change": -0.17, "pct_chg": -1.5554, "vol": 397739.67, "amount": 430479.775},
    {"ts_code": "600331.SH", "trade_date": "20251009", "open": 10.78, "high": 11.05, "low": 10.62, "close": 10.93, "pre_close": 10.58, "change": 0.35, "pct_chg": 3.3081, "vol": 600024.15, "amount": 654328.967},
    {"ts_code": "600331.SH", "trade_date": "20250930", "open": 10.46, "high": 10.71, "low": 10.36, "close": 10.58, "pre_close": 10.48, "change": 0.1, "pct_chg": 0.9542, "vol": 445863.12, "amount": 470332.181},
    {"ts_code": "600331.SH", "trade_date": "20250929", "open": 9.87, "high": 10.5, "low": 9.66, "close": 10.48, "pre_close": 9.88, "change": 0.6, "pct_chg": 6.0729, "vol": 887487.41, "amount": 897604.289},
    {"ts_code": "600331.SH", "trade_date": "20250926", "open": 10.2, "high": 10.35, "low": 9.86, "close": 9.88, "pre_close": 10.2, "change": -0.32, "pct_chg": -3.1373, "vol": 545257.95, "amount": 548225.701},
    {"ts_code": "600331.SH", "trade_date": "20250925", "open": 10.6, "high": 10.72, "low": 10.16, "close": 10.2, "pre_close": 10.41, "change": -0.21, "pct_chg": -2.0173, "vol": 606209.34, "amount": 628285.385},
    {"ts_code": "600331.SH", "trade_date": "20250924", "open": 10.76, "high": 10.81, "low": 10.3, "close": 10.41, "pre_close": 10.82, "change": -0.41, "pct_chg": -3.7893, "vol": 651000.69, "amount": 680872.992},
    {"ts_code": "600331.SH", "trade_date": "20250923", "open": 11.0, "high": 11.05, "low": 10.55, "close": 10.82, "pre_close": 11.0, "change": -0.18, "pct_chg": -1.6364, "vol": 497784.61, "amount": 533141.284},
    {"ts_code": "600331.SH", "trade_date": "20250922", "open": 11.35, "high": 11.51, "low": 10.9, "close": 11.0, "pre_close": 11.43, "change": -0.43, "pct_chg": -3.762, "vol": 588840.34, "amount": 649518.705},
    {"ts_code": "600331.SH", "trade_date": "20250919", "open": 10.99, "high": 11.59, "low": 10.96, "close": 11.43, "pre_close": 10.99, "change": 0.44, "pct_chg": 4.0036, "vol": 609303.39, "amount": 688487.4},
    {"ts_code": "600331.SH", "trade_date": "20250918", "open": 11.17, "high": 11.34, "low": 10.86, "close": 10.99, "pre_close": 11.3, "change": -0.31, "pct_chg": -2.7434, "vol": 478903.93, "amount": 531908.402},
    {"ts_code": "600331.SH", "trade_date": "20250917", "open": 11.46, "high": 11.47, "low": 11.14, "close": 11.3, "pre_close": 11.46, "change": -0.16, "pct_chg": -1.3962, "vol": 407741.97, "amount": 459187.177},
    {"ts_code": "600331.SH", "trade_date": "20250916", "open": 11.5, "high": 11.57, "low": 10.96, "close": 11.46, "pre_close": 11.49, "change": -0.03, "pct_chg": -0.2611, "vol": 659657.27, "amount": 737349.354},
    {"ts_code": "600331.SH", "trade_date": "20250915", "open": 11.56, "high": 11.65, "low": 11.33, "close": 11.49, "pre_close": 11.6, "change": -0.11, "pct_chg": -0.9483, "vol": 566510.99, "amount": 651095.158},
    {"ts_code": "600331.SH", "trade_date": "20250912", "open": 11.29, "high": 11.83, "low": 11.22, "close": 11.6, "pre_close": 11.22, "change": 0.38, "pct_chg": 3.3868, "vol": 823796.51, "amount": 953977.541},
    {"ts_code": "600331.SH", "trade_date": "20250911", "open": 11.48, "high": 11.5, "low": 10.86, "close": 11.22, "pre_close": 11.27, "change": -0.05, "pct_chg": -0.4437, "vol": 779134.11, "amount": 865075.464},
    {"ts_code": "600331.SH", "trade_date": "20250910", "open": 10.82, "high": 11.39, "low": 10.82, "close": 11.27, "pre_close": 10.99, "change": 0.28, "pct_chg": 2.5478, "vol": 551580.62, "amount": 616331.929},
    {"ts_code": "600331.SH", "trade_date": "20250909", "open": 11.01, "high": 11.26, "low": 10.78, "close": 10.99, "pre_close": 10.99, "change": 0.0, "pct_chg": 0.0, "vol": 565215.21, "amount": 623655.365},
    {"ts_code": "600331.SH", "trade_date": "20250908", "open": 10.23, "high": 11.06, "low": 10.22, "close": 10.99, "pre_close": 10.18, "change": 0.81, "pct_chg": 7.9568, "vol": 754489.73, "amount": 811142.177},
    {"ts_code": "600331.SH", "trade_date": "20250905", "open": 9.87, "high": 10.21, "low": 9.81, "close": 10.18, "pre_close": 9.88, "change": 0.3, "pct_chg": 3.0364, "vol": 399644.61, "amount": 399547.672},
    {"ts_code": "600331.SH", "trade_date": "20250904", "open": 9.95, "high": 10.06, "low": 9.64, "close": 9.88, "pre_close": 9.95, "change": -0.07, "pct_chg": -0.7035, "vol": 605599.24, "amount": 597495.159},
    {"ts_code": "600331.SH", "trade_date": "20250903", "open": 10.94, "high": 11.0, "low": 9.9, "close": 9.95, "pre_close": 10.83, "change": -0.88, "pct_chg": -8.1256, "vol": 828929.39, "amount": 848600.133},
    {"ts_code": "600331.SH", "trade_date": "20250902", "open": 10.99, "high": 11.05, "low": 10.67, "close": 10.83, "pre_close": 11.0, "change": -0.17, "pct_chg": -1.5455, "vol": 418796.94, "amount": 451663.034},
    {"ts_code": "600331.SH", "trade_date": "20250901", "open": 11.02, "high": 11.11, "low": 10.86, "close": 11.0, "pre_close": 10.98, "change": 0.02, "pct_chg": 0.1821, "vol": 456833.07, "amount": 502447.59},
    {"ts_code": "600331.SH", "trade_date": "20250829", "open": 11.1, "high": 11.15, "low": 10.85, "close": 10.98, "pre_close": 11.03, "change": -0.05, "pct_chg": -0.4533, "vol": 436773.28, "amount": 480718.669},
    {"ts_code": "600331.SH", "trade_date": "20250828", "open": 10.56, "high": 11.04, "low": 10.52, "close": 11.03, "pre_close": 10.52, "change": 0.51, "pct_chg": 4.8479, "vol": 564677.99, "amount": 606422.9},
    {"ts_code": "600331.SH", "trade_date": "20250827", "open": 11.02, "high": 11.07, "low": 10.52, "close": 10.52, "pre_close": 11.02, "change": -0.5, "pct_chg": -4.5372, "vol": 513454.46, "amount": 553603.897},
    {"ts_code": "600331.SH", "trade_date": "20250826", "open": 10.98, "high": 11.18, "low": 10.96, "close": 11.02, "pre_close": 11.01, "change": 0.01, "pct_chg": 0.0908, "vol": 363694.99, "amount": 402117.436},
    {"ts_code": "600331.SH", "trade_date": "20250825", "open": 11.37, "high": 11.52, "low": 10.93, "close": 11.01, "pre_close": 11.37, "change": -0.36, "pct_chg": -3.1662, "vol": 834566.54, "amount": 934377.28},
    {"ts_code": "600331.SH", "trade_date": "20250822", "open": 10.7, "high": 11.45, "low": 10.66, "close": 11.37, "pre_close": 10.75, "change": 0.62, "pct_chg": 5.7674, "vol": 855832.28, "amount": 957248.178},
    {"ts_code": "600331.SH", "trade_date": "20250821", "open": 10.59, "high": 11.03, "low": 10.52, "close": 10.75, "pre_close": 10.6, "change": 0.15, "pct_chg": 1.4151, "vol": 586088.24, "amount": 628643.882},
    {"ts_code": "600331.SH", "trade_date": "20250820", "open": 10.59, "high": 10.94, "low": 10.47, "close": 10.6, "pre_close": 10.58, "change": 0.02, "pct_chg": 0.189, "vol": 569641.03, "amount": 607268.412},
    {"ts_code": "600331.SH", "trade_date": "20250819", "open": 10.55, "high": 10.69, "low": 10.42, "close": 10.58, "pre_close": 10.58, "change": 0.0, "pct_chg": 0.0, "vol": 350448.15, "amount": 368557.263},
    {"ts_code": "600331.SH", "trade_date": "20250818", "open": 10.53, "high": 10.72, "low": 10.43, "close": 10.58, "pre_close": 10.48, "change": 0.1, "pct_chg": 0.9542, "vol": 446467.85, "amount": 471939.811},
    {"ts_code": "600331.SH", "trade_date": "20250815", "open": 10.01, "high": 10.5, "low": 9.94, "close": 10.48, "pre_close": 10.02, "change": 0.46, "pct_chg": 4.5908, "vol": 503853.37, "amount": 518855.955},
    {"ts_code": "600331.SH", "trade_date": "20250814", "open": 10.56, "high": 10.56, "low": 10.02, "close": 10.02, "pre_close": 10.6, "change": -0.58, "pct_chg": -5.4717, "vol": 634011.58, "amount": 649809.614},
    {"ts_code": "600331.SH", "trade_date": "20250813", "open": 10.43, "high": 10.68, "low": 10.39, "close": 10.6, "pre_close": 10.41, "change": 0.19, "pct_chg": 1.8252, "vol": 453509.49, "amount": 477254.962},
    {"ts_code": "600331.SH", "trade_date": "20250812", "open": 10.39, "high": 10.78, "low": 10.35, "close": 10.41, "pre_close": 10.51, "change": -0.1, "pct_chg": -0.9515, "vol": 363649.61, "amount": 380209.566},
    {"ts_code": "600331.SH", "trade_date": "20250811", "open": 10.67, "high": 10.84, "low": 10.48, "close": 10.51, "pre_close": 10.67, "change": -0.16, "pct_chg": -1.4995, "vol": 599519.4, "amount": 636178.093},
    {"ts_code": "600331.SH", "trade_date": "20250808", "open": 10.32, "high": 10.7, "low": 10.23, "close": 10.67, "pre_close": 10.32, "change": 0.35, "pct_chg": 3.3915, "vol": 696590.63, "amount": 732510.871},
    {"ts_code": "600331.SH", "trade_date": "20250807", "open": 9.71, "high": 10.39, "low": 9.66, "close": 10.32, "pre_close": 9.74, "change": 0.58, "pct_chg": 5.9548, "vol": 580463.79, "amount": 584708.578},
    {"ts_code": "600331.SH", "trade_date": "20250806", "open": 9.72, "high": 9.82, "low": 9.68, "close": 9.74, "pre_close": 9.72, "change": 0.02, "pct_chg": 0.2058, "vol": 229447.72, "amount": 223764.078},
    {"ts_code": "600331.SH", "trade_date": "20250805", "open": 9.57, "high": 9.75, "low": 9.52, "close": 9.72, "pre_close": 9.57, "change": 0.15, "pct_chg": 1.5674, "vol": 268745.95, "amount": 260436.445},
    {"ts_code": "600331.SH", "trade_date": "20250804", "open": 9.41, "high": 9.58, "low": 9.15, "close": 9.57, "pre_close": 9.45, "change": 0.12, "pct_chg": 1.2698, "vol": 277630.32, "amount": 261054.607},
    {"ts_code": "600331.SH", "trade_date": "20250801", "open": 9.42, "high": 9.53, "low": 9.25, "close": 9.45, "pre_close": 9.42, "change": 0.03, "pct_chg": 0.3185, "vol": 267954.15, "amount": 251529.793},
    {"ts_code": "600331.SH", "trade_date": "20250731", "open": 9.51, "high": 9.65, "low": 9.38, "close": 9.42, "pre_close": 9.65, "change": -0.23, "pct_chg": -2.3834, "vol": 364012.67, "amount": 345753.251},
    {"ts_code": "600331.SH", "trade_date": "20250730", "open": 9.82, "high": 9.91, "low": 9.53, "close": 9.65, "pre_close": 9.81, "change": -0.16, "pct_chg": -1.631, "vol": 370500.96, "amount": 358909.797},
    {"ts_code": "600331.SH", "trade_date": "20250729", "open": 9.71, "high": 9.94, "low": 9.71, "close": 9.81, "pre_close": 9.78, "change": 0.03, "pct_chg": 0.3067, "vol": 276155.66, "amount": 270925.282},
    {"ts_code": "600331.SH", "trade_date": "20250728", "open": 9.7, "high": 10.05, "low": 9.52, "close": 9.78, "pre_close": 9.76, "change": 0.02, "pct_chg": 0.2049, "vol": 508473.1, "amount": 498091.724},
    {"ts_code": "600331.SH", "trade_date": "20250725", "open": 9.58, "high": 9.85, "low": 9.43, "close": 9.76, "pre_close": 9.58, "change": 0.18, "pct_chg": 1.8789, "vol": 453800.91, "amount": 437172.767},
    {"ts_code": "600331.SH", "trade_date": "20250724", "open": 9.55, "high": 9.71, "low": 9.41, "close": 9.58, "pre_close": 9.63, "change": -0.05, "pct_chg": -0.5192, "vol": 517261.0, "amount": 494159.05},
    {"ts_code": "600331.SH", "trade_date": "20250723", "open": 9.03, "high": 9.83, "low": 9.03, "close": 9.63, "pre_close": 9.03, "change": 0.6, "pct_chg": 6.6445, "vol": 768640.96, "amount": 728956.538},
    {"ts_code": "600331.SH", "trade_date": "20250722", "open": 9.02, "high": 9.05, "low": 8.92, "close": 9.03, "pre_close": 9.06, "change": -0.03, "pct_chg": -0.3311, "vol": 285733.01, "amount": 257081.727},
    {"ts_code": "600331.SH", "trade_date": "20250721", "open": 8.8, "high": 9.1, "low": 8.72, "close": 9.06, "pre_close": 8.7, "change": 0.36, "pct_chg": 4.1379, "vol": 506760.13, "amount": 453670.055},
    {"ts_code": "600331.SH", "trade_date": "20250718", "open": 8.67, "high": 8.78, "low": 8.65, "close": 8.7, "pre_close": 8.68, "change": 0.02, "pct_chg": 0.2304, "vol": 212384.0, "amount": 184945.873},
    {"ts_code": "600331.SH", "trade_date": "20250717", "open": 8.55, "high": 8.8, "low": 8.55, "close": 8.68, "pre_close": 8.53, "change": 0.15, "pct_chg": 1.7585, "vol": 256183.41, "amount": 222866.842},
    {"ts_code": "600331.SH", "trade_date": "20250716", "open": 8.48, "high": 8.61, "low": 8.4, "close": 8.53, "pre_close": 8.46, "change": 0.07, "pct_chg": 0.8274, "vol": 235656.74, "amount": 200644.069},
    {"ts_code": "600331.SH", "trade_date": "20250715", "open": 8.52, "high": 8.59, "low": 8.3, "close": 8.46, "pre_close": 8.61, "change": -0.15, "pct_chg": -1.7422, "vol": 364644.91, "amount": 308119.699},
    {"ts_code": "600331.SH", "trade_date": "20250714", "open": 8.72, "high": 8.73, "low": 8.57, "close": 8.61, "pre_close": 8.7, "change": -0.09, "pct_chg": -1.0345, "vol": 200648.67, "amount": 173455.978},
    {"ts_code": "600331.SH", "trade_date": "20250711", "open": 8.74, "high": 8.77, "low": 8.6, "close": 8.7, "pre_close": 8.74, "change": -0.04, "pct_chg": -0.4577, "vol": 318129.0, "amount": 276306.644},
    {"ts_code": "600331.SH", "trade_date": "20250710", "open": 8.81, "high": 8.88, "low": 8.69, "close": 8.74, "pre_close": 8.83, "change": -0.09, "pct_chg": -1.0193, "vol": 242368.5, "amount": 212575.296},
    {"ts_code": "600331.SH", "trade_date": "20250709", "open": 8.99, "high": 9.07, "low": 8.79, "close": 8.83, "pre_close": 8.93, "change": -0.1, "pct_chg": -1.1198, "vol": 323575.0, "amount": 287671.815},
    {"ts_code": "600331.SH", "trade_date": "20250708", "open": 8.77, "high": 8.99, "low": 8.76, "close": 8.93, "pre_close": 8.79, "change": 0.14, "pct_chg": 1.5927, "vol": 239248.27, "amount": 212990.106},
    {"ts_code": "600331.SH", "trade_date": "20250707", "open": 8.78, "high": 8.85, "low": 8.66, "close": 8.79, "pre_close": 8.72, "change": 0.07, "pct_chg": 0.8028, "vol": 242105.1, "amount": 211698.961},
    {"ts_code": "600331.SH", "trade_date": "20250704", "open": 8.8, "high": 8.92, "low": 8.71, "close": 8.72, "pre_close": 8.92, "change": -0.2, "pct_chg": -2.2422, "vol": 281324.97, "amount": 246748.294}
]

# Sort by trade_date ascending
raw_data.sort(key=lambda x: x["trade_date"])

# ========== 1. Save CSV ==========
csv_path = "/Users/huangkexin/dev/quant_study/hongda_600331_daily.csv"
fieldnames = ["trade_date", "open", "high", "low", "close", "pre_close", "change", "pct_chg", "vol", "amount"]
with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for d in raw_data:
        writer.writerow({k: d[k] for k in fieldnames})

print(f"CSV saved: {csv_path} ({len(raw_data)} rows)")

# ========== 2. Compute Analysis ==========
closes = [d["close"] for d in raw_data]
volumes = [d["vol"] for d in raw_data]
amounts = [d["amount"] for d in raw_data]
pct_chgs = [d["pct_chg"] for d in raw_data]
dates = [d["trade_date"] for d in raw_data]

n = len(closes)
close_min = min(closes)
close_max = max(closes)
close_mean = sum(closes) / n
close_median = sorted(closes)[n // 2] if n % 2 == 1 else (sorted(closes)[n // 2 - 1] + sorted(closes)[n // 2]) / 2

# std deviation
import math
close_std = math.sqrt(sum((x - close_mean) ** 2 for x in closes) / n)

first_close = closes[0]
last_close = closes[-1]
total_return = (last_close - first_close) / first_close * 100

up_days = sum(1 for x in pct_chgs if x > 0)
down_days = sum(1 for x in pct_chgs if x < 0)
flat_days = sum(1 for x in pct_chgs if x == 0)

avg_vol = sum(volumes) / n
avg_amount = sum(amounts) / n

max_pct_chg = max(pct_chgs)
min_pct_chg = min(pct_chgs)
max_pct_date = dates[pct_chgs.index(max_pct_chg)]
min_pct_date = dates[pct_chgs.index(min_pct_chg)]

max_vol = max(volumes)
max_vol_date = dates[volumes.index(max_vol)]

# MA5, MA10, MA20, MA60
def ma(data, window):
    result = []
    for i in range(len(data)):
        if i < window - 1:
            result.append(None)
        else:
            result.append(round(sum(data[i-window+1:i+1]) / window, 2))
    return result

ma5 = ma(closes, 5)
ma10 = ma(closes, 10)
ma20 = ma(closes, 20)
ma60 = ma(closes, 60)

# Recent trend
recent_20 = closes[-20:] if n >= 20 else closes
recent_20_avg = sum(recent_20) / len(recent_20)

# Stage analysis
q1_end_idx = next((i for i, d in enumerate(dates) if d >= "20251001"), n // 4)
q2_end_idx = next((i for i, d in enumerate(dates) if d >= "20260101"), n // 2)
q3_end_idx = next((i for i, d in enumerate(dates) if d >= "20260401"), 3 * n // 4)

stages = [
    ("第一阶段: 2025Q3 (7-9月)", closes[:q1_end_idx]),
    ("第二阶段: 2025Q4 (10-12月)", closes[q1_end_idx:q2_end_idx]),
    ("第三阶段: 2026Q1 (1-3月)", closes[q2_end_idx:q3_end_idx]),
    ("第四阶段: 2026Q2 (4-7月)", closes[q3_end_idx:]),
]

# Fibonacci retracement
fib_high = close_max
fib_low = close_min
diff = fib_high - fib_low
fib_levels = {
    "0%": fib_low,
    "23.6%": fib_low + 0.236 * diff,
    "38.2%": fib_low + 0.382 * diff,
    "50%": fib_low + 0.5 * diff,
    "61.8%": fib_low + 0.618 * diff,
    "78.6%": fib_low + 0.786 * diff,
    "100%": fib_high,
}

# ========== 3. Generate HTML ==========
dates_js = [f"'{d[:4]}-{d[4:6]}-{d[6:]}'" for d in dates]
closes_js = [f"{c:.2f}" for c in closes]
ma5_js = ["null" if v is None else f"{v:.2f}" for v in ma5]
ma10_js = ["null" if v is None else f"{v:.2f}" for v in ma10]
ma20_js = ["null" if v is None else f"{v:.2f}" for v in ma20]
ma60_js = ["null" if v is None else f"{v:.2f}" for v in ma60]
volumes_js = [f"{v:.0f}" for v in volumes]

html_path = "/Users/huangkexin/dev/quant_study/hongda_600331_report.html"

html_content = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>宏达股份(600331.SH) 交易数据分析报告</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', sans-serif; background: #f5f6fa; color: #333; line-height: 1.6; }}
  .container {{ max-width: 1200px; margin: 0 auto; padding: 20px; }}
  .header {{ background: linear-gradient(135deg, #e74c3c 0%, #c0392b 100%); color: #fff; padding: 40px 30px; border-radius: 16px; margin-bottom: 24px; }}
  .header h1 {{ font-size: 28px; margin-bottom: 8px; }}
  .header .subtitle {{ opacity: 0.9; font-size: 14px; }}
  .card {{ background: #fff; border-radius: 12px; padding: 24px; margin-bottom: 20px; box-shadow: 0 2px 12px rgba(0,0,0,0.06); }}
  .card h2 {{ font-size: 20px; margin-bottom: 16px; padding-bottom: 10px; border-bottom: 2px solid #f0f0f0; color: #2c3e50; }}
  .stats-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 16px; }}
  .stat-item {{ background: #f8f9fc; border-radius: 10px; padding: 16px; text-align: center; }}
  .stat-item .label {{ font-size: 13px; color: #7f8c8d; margin-bottom: 6px; }}
  .stat-item .value {{ font-size: 22px; font-weight: 700; }}
  .stat-item .value.red {{ color: #e74c3c; }}
  .stat-item .value.green {{ color: #27ae60; }}
  .chart-container {{ position: relative; height: 400px; margin: 20px 0; }}
  .chart-container-tall {{ position: relative; height: 500px; margin: 20px 0; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
  table th, table td {{ padding: 10px 12px; text-align: left; border-bottom: 1px solid #eee; }}
  table th {{ background: #f8f9fc; font-weight: 600; color: #555; }}
  table tr:hover {{ background: #f0f4ff; }}
  .section-text {{ font-size: 15px; color: #555; margin-bottom: 16px; }}
  .section-text ul {{ list-style: none; padding: 0; }}
  .section-text ul li {{ padding: 6px 0; padding-left: 20px; position: relative; }}
  .section-text ul li::before {{ content: '▸'; position: absolute; left: 0; color: #e74c3c; }}
  .highlight {{ background: #fff3cd; padding: 2px 6px; border-radius: 3px; font-weight: 600; }}
  .footer {{ text-align: center; color: #999; font-size: 12px; padding: 20px; }}
  .badge {{ display: inline-block; padding: 2px 8px; border-radius: 4px; font-size: 12px; font-weight: 600; }}
  .badge-up {{ background: #fdecea; color: #e74c3c; }}
  .badge-down {{ background: #e8f8f0; color: #27ae60; }}
</style>
</head>
<body>
<div class="container">

<div class="header">
  <h1>宏达股份 (600331.SH)</h1>
  <div class="subtitle">交易日线数据分析报告 | {dates[0][:4]}-{dates[0][4:6]}-{dates[0][6:]} 至 {dates[-1][:4]}-{dates[-1][4:6]}-{dates[-1][6:]} | 共 {n} 个交易日</div>
  <div class="subtitle" style="margin-top:4px;">行业: 农药化肥 | 地区: 四川 | 最终控制人: 四川省国资委 (地方国企)</div>
</div>

<!-- 核心指标 -->
<div class="card">
  <h2>核心指标概览</h2>
  <div class="stats-grid">
    <div class="stat-item">
      <div class="label">期初收盘价</div>
      <div class="value">¥{first_close:.2f}</div>
    </div>
    <div class="stat-item">
      <div class="label">最新收盘价</div>
      <div class="value {'red' if total_return >= 0 else 'green'}">¥{last_close:.2f}</div>
    </div>
    <div class="stat-item">
      <div class="label">区间涨跌幅</div>
      <div class="value {'red' if total_return >= 0 else 'green'}">{total_return:+.2f}%</div>
    </div>
    <div class="stat-item">
      <div class="label">区间最高</div>
      <div class="value red">¥{close_max:.2f}</div>
    </div>
    <div class="stat-item">
      <div class="label">区间最低</div>
      <div class="value green">¥{close_min:.2f}</div>
    </div>
    <div class="stat-item">
      <div class="label">均值</div>
      <div class="value">¥{close_mean:.2f}</div>
    </div>
    <div class="stat-item">
      <div class="label">中位数</div>
      <div class="value">¥{close_median:.2f}</div>
    </div>
    <div class="stat-item">
      <div class="label">标准差</div>
      <div class="value">¥{close_std:.2f}</div>
    </div>
  </div>
</div>

<!-- 涨跌统计 -->
<div class="card">
  <h2>涨跌统计</h2>
  <div class="stats-grid">
    <div class="stat-item">
      <div class="label">上涨天数</div>
      <div class="value red">{up_days} <span style="font-size:13px">({up_days/n*100:.1f}%)</span></div>
    </div>
    <div class="stat-item">
      <div class="label">下跌天数</div>
      <div class="value green">{down_days} <span style="font-size:13px">({down_days/n*100:.1f}%)</span></div>
    </div>
    <div class="stat-item">
      <div class="label">平盘天数</div>
      <div class="value">{flat_days}</div>
    </div>
    <div class="stat-item">
      <div class="label">最大单日涨幅</div>
      <div class="value red">+{max_pct_chg:.2f}%</div>
    </div>
    <div class="stat-item">
      <div class="label">最大单日跌幅</div>
      <div class="value green">{min_pct_chg:.2f}%</div>
    </div>
    <div class="stat-item">
      <div class="label">日均成交量</div>
      <div class="value">{avg_vol/10000:.0f}<span style="font-size:12px"> 万手</span></div>
    </div>
    <div class="stat-item">
      <div class="label">日均成交额</div>
      <div class="value">{avg_amount/10000:.0f}<span style="font-size:12px"> 万元</span></div>
    </div>
    <div class="stat-item">
      <div class="label">最大成交量日</div>
      <div class="value" style="font-size:14px">{max_vol_date[:4]}-{max_vol_date[4:6]}-{max_vol_date[6:]}</div>
    </div>
  </div>
</div>

<!-- 收盘价走势图 -->
<div class="card">
  <h2>每日收盘价走势</h2>
  <div class="chart-container-tall">
    <canvas id="closeChart"></canvas>
  </div>
</div>

<!-- 成交量走势 -->
<div class="card">
  <h2>每日成交量</h2>
  <div class="chart-container">
    <canvas id="volChart"></canvas>
  </div>
</div>

<!-- 各阶段分析 -->
<div class="card">
  <h2>四阶段表现分析</h2>
  <table>
    <tr><th>阶段</th><th>交易日数</th><th>阶段初</th><th>阶段末</th><th>涨跌幅</th><th>均值</th><th>最高</th><th>最低</th></tr>
"""
for label, stage_closes in stages:
    if len(stage_closes) == 0:
        continue
    s_first = stage_closes[0]
    s_last = stage_closes[-1]
    s_chg = (s_last - s_first) / s_first * 100
    s_mean = sum(stage_closes) / len(stage_closes)
    s_max = max(stage_closes)
    s_min = min(stage_closes)
    chg_class = "red" if s_chg >= 0 else "green"
    html_content += f"""    <tr>
      <td><strong>{label}</strong></td>
      <td>{len(stage_closes)}</td>
      <td>¥{s_first:.2f}</td>
      <td>¥{s_last:.2f}</td>
      <td class="{chg_class}" style="font-weight:700">{s_chg:+.2f}%</td>
      <td>¥{s_mean:.2f}</td>
      <td>¥{s_max:.2f}</td>
      <td>¥{s_min:.2f}</td>
    </tr>
"""

html_content += """  </table>
</div>

<!-- 技术分析 -->
<div class="card">
  <h2>技术指标分析</h2>
  <div class="section-text">
    <h3 style="font-size:16px; margin-bottom:10px;">均线系统</h3>
    <table>
      <tr><th>均线</th><th>最新值</th><th>与当前价关系</th></tr>
"""
for name, ma_vals in [("MA5", ma5), ("MA10", ma10), ("MA20", ma20), ("MA60", ma60)]:
    latest = ma_vals[-1]
    if latest is not None:
        relation = "上方" if last_close > latest else ("下方" if last_close < latest else "持平")
        color = "#e74c3c" if last_close > latest else "#27ae60"
        html_content += f'      <tr><td>{name}</td><td>¥{latest:.2f}</td><td style="color:{color};font-weight:600;">当前价在{name}{relation}</td></tr>\n'
    else:
        html_content += f'      <tr><td>{name}</td><td>--</td><td>数据不足</td></tr>\n'

html_content += f"""    </table>
  </div>
  <div class="section-text" style="margin-top:16px;">
    <h3 style="font-size:16px; margin-bottom:10px;">斐波那契回撤位 (基于区间 ¥{close_min:.2f} - ¥{close_max:.2f})</h3>
    <table>
      <tr><th>级别</th><th>价格</th><th>与当前价差距</th></tr>
"""
for level, price in fib_levels.items():
    gap = last_close - price
    gap_str = f"+{gap:.2f}" if gap > 0 else f"{gap:.2f}"
    color = "#e74c3c" if gap > 0 else "#27ae60"
    html_content += f'      <tr><td>{level}</td><td>¥{price:.2f}</td><td style="color:{color};">{gap_str}</td></tr>\n'

html_content += """    </table>
  </div>
</div>

<!-- 综合分析 -->
<div class="card">
  <h2>综合分析与总结</h2>
  <div class="section-text">
"""

# Generate analysis text
if total_return > 0:
    html_content += f'    <p>📈 <strong>整体趋势：</strong>过去一年宏达股份呈现<strong style="color:#e74c3c;">上涨</strong>趋势，从 ¥{first_close:.2f} 上涨至 ¥{last_close:.2f}，累计涨幅 <strong style="color:#e74c3c;">{total_return:+.2f}%</strong>。</p>\n'
else:
    html_content += f'    <p>📉 <strong>整体趋势：</strong>过去一年宏达股份呈现<strong style="color:#27ae60;">下跌</strong>趋势，从 ¥{first_close:.2f} 下跌至 ¥{last_close:.2f}，累计跌幅 <strong style="color:#27ae60;">{total_return:.2f}%</strong>。</p>\n'

html_content += f"""    <p>📊 <strong>波动特征：</strong>标准差为 ¥{close_std:.2f}，变异系数 {close_std/close_mean*100:.1f}%。价格波动区间 [¥{close_min:.2f}, ¥{close_max:.2f}]，振幅 {(close_max-close_min)/close_min*100:.1f}%。</p>
    <p>📅 <strong>涨跌分布：</strong>{n}个交易日中，{up_days}天上涨（占比{up_days/n*100:.1f}%），{down_days}天下跌（占比{down_days/n*100:.1f}%）。</p>
    <p>⚠️ <strong>极端波动：</strong>最大单日涨幅 +{max_pct_chg:.2f}%（{max_pct_date[:4]}-{max_pct_date[4:6]}-{max_pct_date[6:]}），最大单日跌幅 {min_pct_chg:.2f}%（{min_pct_date[:4]}-{min_pct_date[4:6]}-{min_pct_date[6:]}）。</p>
    <p>💡 <strong>成交量：</strong>日均成交量 {avg_vol/10000:.0f} 万手，日成交额 {avg_amount/10000:.0f} 万元。最大成交量出现在 {max_vol_date[:4]}-{max_vol_date[4:6]}-{max_vol_date[6:]}（{max_vol/10000:.0f} 万手）。</p>
"""

# MA analysis
ma60_latest = ma60[-1] if ma60[-1] is not None else None
if ma60_latest:
    trend_desc = "多头排列" if last_close > ma60_latest else "空头排列"
    if last_close > ma5[-1] > ma10[-1] > ma20[-1] > ma60_latest:
        trend_desc = "多头排列（短期显著强于中期）"
    elif last_close < ma5[-1] < ma10[-1] < ma20[-1] < ma60_latest:
        trend_desc = "空头排列（短期显著弱于中期）"
    html_content += f'    <p>📐 <strong>均线形态：</strong>当前均线系统呈<strong>{trend_desc}</strong>状态。</p>\n'

# Risk assessment
volatility = close_std / close_mean
risk_level = "低" if volatility < 0.1 else ("中等" if volatility < 0.25 else "高")
html_content += f'    <p>🔒 <strong>风险提示：</strong>该股波动率处于<strong>{risk_level}</strong>水平（变异系数 {volatility*100:.1f}%），请注意仓位管理。本报告仅供参考，不构成投资建议。</p>\n'

html_content += """  </div>
</div>

<div class="footer">
  数据来源: Tushare | 宏达股份(600331.SH) | 报告生成时间: """ + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + """<br>
  <span style="color:#e74c3c;">⚠ 免责声明：本报告仅供参考，不构成任何投资建议。投资有风险，入市需谨慎。</span>
</div>

</div>

<script>
// 收盘价 + 均线图
const ctx = document.getElementById('closeChart').getContext('2d');
const closeChart = new Chart(ctx, {
  type: 'line',
  data: {
    labels: [""" + ",".join(dates_js) + """],
    datasets: [
      {
        label: '收盘价',
        data: [""" + ",".join(closes_js) + """],
        borderColor: '#e74c3c',
        backgroundColor: 'rgba(231, 76, 60, 0.08)',
        fill: true,
        borderWidth: 2,
        pointRadius: 0,
        tension: 0.1,
      },
      {
        label: 'MA5',
        data: [""" + ",".join(ma5_js) + """],
        borderColor: '#f39c12',
        borderWidth: 1.2,
        pointRadius: 0,
        fill: false,
        tension: 0.2,
      },
      {
        label: 'MA10',
        data: [""" + ",".join(ma10_js) + """],
        borderColor: '#3498db',
        borderWidth: 1.2,
        pointRadius: 0,
        fill: false,
        tension: 0.2,
      },
      {
        label: 'MA20',
        data: [""" + ",".join(ma20_js) + """],
        borderColor: '#9b59b6',
        borderWidth: 1.2,
        pointRadius: 0,
        fill: false,
        tension: 0.2,
      },
      {
        label: 'MA60',
        data: [""" + ",".join(ma60_js) + """],
        borderColor: '#1abc9c',
        borderWidth: 1.5,
        pointRadius: 0,
        fill: false,
        tension: 0.2,
        borderDash: [5, 3],
      }
    ]
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      title: { display: true, text: '宏达股份(600331.SH) 每日收盘价 & 均线', font: { size: 16 } },
      tooltip: { mode: 'index', intersect: false },
      legend: { position: 'top' }
    },
    scales: {
      x: { display: true, title: { display: true, text: '日期' }, ticks: { maxTicksLimit: 15 } },
      y: { display: true, title: { display: true, text: '价格 (¥)' }, ticks: { callback: v => '¥' + v.toFixed(2) } }
    }
  }
});

// 成交量图
const ctx2 = document.getElementById('volChart').getContext('2d');
const volChart = new Chart(ctx2, {
  type: 'bar',
  data: {
    labels: [""" + ",".join(dates_js) + """],
    datasets: [{
      label: '成交量 (手)',
      data: [""" + ",".join(volumes_js) + """],
      backgroundColor: 'rgba(52, 152, 219, 0.5)',
      borderColor: 'rgba(52, 152, 219, 0.8)',
      borderWidth: 1,
    }]
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      title: { display: true, text: '宏达股份(600331.SH) 每日成交量', font: { size: 16 } },
      legend: { display: false },
      tooltip: { callbacks: { label: ctx => ctx.parsed.y.toLocaleString() + ' 手' } }
    },
    scales: {
      x: { display: true, title: { display: true, text: '日期' }, ticks: { maxTicksLimit: 15 } },
      y: { display: true, title: { display: true, text: '成交量 (手)' }, ticks: { callback: v => (v/10000).toFixed(0) + '万' } }
    }
  }
});
</script>

</body>
</html>"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"HTML saved: {html_path}")
print("Done!")
