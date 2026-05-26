"""
自动报表 —— 把多个 Excel 合并成一张总表，自动算汇总
用法：python report_merger.py
类比：把三个分店的流水单，订成一本总账本
"""
import os                          # 找文件
from openpyxl import Workbook, load_workbook  # 读写 Excel

# --- 第 1 步：读取所有原始数据 ---
INPUT = "原始数据"
OUTPUT = "汇总报表.xlsx"

all_rows = []      # 大口袋，装所有数据
for fname in os.listdir(INPUT):
    if not fname.endswith(".xlsx"):
        continue
    city = fname.replace(".xlsx", "")        # 从文件名提取城市名
    wb = load_workbook(os.path.join(INPUT, fname))
    ws = wb.active
    for row in ws.iter_rows(min_row=2, values_only=True):
        all_rows.append([city] + list(row))   # 前面加上城市列

# --- 第 2 步：写入汇总表 ---
wb = Workbook()
ws = wb.active
ws.title = "全部数据"
ws.append(["城市", "日期", "产品", "销量", "金额"])  # 表头
for row in all_rows:
    ws.append(row)

# --- 第 3 步：自动计算汇总 ---
ws2 = wb.create_sheet("汇总统计")
ws2.append(["分类", "值", "金额合计"])
total_amount = 0
for row in all_rows:
    total_amount += row[4]  # 第5列是金额
ws2.append(["总金额", "所有地区", total_amount])

# 每个城市小计
cities = {}
for row in all_rows:
    city = row[0]
    cities[city] = cities.get(city, 0) + row[4]
for city, amount in cities.items():
    ws2.append([f"{city}小计", city, amount])

wb.save(OUTPUT)
print(f"搞定！已生成 {OUTPUT}")
print(f"共合并 {len(all_rows)} 条记录，总金额 ¥{total_amount}")
