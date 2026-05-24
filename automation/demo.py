"""
完整演示流程
生成演示数据 + 运行全部自动化模块
"""
import os
import csv
import random
from pathlib import Path
from datetime import datetime, timedelta

# 设置工作目录
os.chdir(Path(__file__).parent)


def generate_demo_data():
    """生成演示数据"""
    print("=" * 60)
    print("  生成演示数据...")
    print("=" * 60)

    # 销售数据
    categories = ['电子', '服装', '食品', '家居', '运动', '美妆', '图书']
    regions = ['北京', '上海', '广州', '深圳', '杭州', '成都', '武汉']
    products = {
        '电子': ['手机', '笔记本', '平板', '耳机', '充电器'],
        '服装': ['T恤', '牛仔裤', '连衣裙', '外套', '运动鞋'],
        '食品': ['零食', '饮料', '水果', '咖啡', '茶'],
        '家居': ['沙发', '台灯', '窗帘', '地毯', '收纳盒'],
        '运动': ['瑜伽垫', '哑铃', '跑步机', '篮球', '护膝'],
        '美妆': ['口红', '面膜', '粉底液', '眼影', '香水'],
        '图书': ['Python编程', '数据分析', '机器学习', '小说', '历史'],
    }

    rows = []
    base_date = datetime(2024, 1, 1)
    # 生成重复数据（用于测试去重）
    dup_row_id = random.randint(50, 100)

    for i in range(200):
        cat = random.choice(categories)
        product = random.choice(products[cat])
        date = base_date + timedelta(days=random.randint(0, 365))
        quantity = random.randint(1, 100)
        unit_price = round(random.uniform(10, 5000), 2)
        total = round(quantity * unit_price, 2)
        region = random.choice(regions)

        row = [i + 1, date.strftime("%Y-%m-%d"), cat, product,
               quantity, unit_price, total, region]

        # 添加一些重复行
        if i == dup_row_id:
            rows.append(row)  # 正常行
            rows.append(row)  # 重复行
        else:
            rows.append(row)

        # 添加一些脏数据
        if i % 30 == 0 and i > 0:
            dirty_row = [i + 1, date.strftime("%Y-%m-%d"), cat, product,
                         '', '', '', ' 广州 ']  # 有空值和多余空格
            rows.append(dirty_row)

    Path("demo_data").mkdir(exist_ok=True)
    filepath = Path("demo_data/sales_data.csv")
    with open(filepath, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', '日期', '类别', '产品', '数量', '单价', '总价', '地区'])
        writer.writerows(rows)

    print(f"  生成 {len(rows)} 行数据（含脏数据+重复行）: {filepath}")

    # 生成第二个文件（用于合并演示）
    filepath2 = Path("demo_data/sales_data_q2.csv")
    with open(filepath2, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', '日期', '类别', '产品', '数量', '单价', '总价', '地区'])
        for i in range(30):
            cat = random.choice(categories)
            product = random.choice(products[cat])
            date = base_date + timedelta(days=random.randint(90, 180))
            quantity = random.randint(1, 50)
            unit_price = round(random.uniform(10, 3000), 2)
            total = round(quantity * unit_price, 2)
            region = random.choice(regions)
            writer.writerow([500 + i, date.strftime("%Y-%m-%d"), cat, product,
                           quantity, unit_price, total, region])

    print(f"  生成 30 行补充数据: {filepath2}\n")


def run_full_demo():
    """运行完整演示"""
    from automation.excel_auto import ExcelAutomator
    from automation.file_auto import FileAutomator
    from automation.web_monitor import WebMonitor

    # 1. 生成数据
    generate_demo_data()

    # 2. Excel 自动化
    print("=" * 60)
    print("  [1/4] Excel 自动化")
    print("=" * 60)
    ea = ExcelAutomator()

    print("\n📌 数据清洗（去重+填充+标准化）")
    ea.clean_data("demo_data/sales_data.csv")

    print("\n📌 多文件合并")
    ea.merge_files("demo_data")

    print("\n📌 自动生成分析报表")
    ea.generate_report("demo_data/sales_data.csv")

    # 3. 文件自动化
    print("\n" + "=" * 60)
    print("  [2/4] 文件自动化")
    print("=" * 60)
    fa = FileAutomator()

    print("\n📌 文件分类整理")
    demo_dir = Path("demo_data/files")
    demo_dir.mkdir(parents=True, exist_ok=True)
    demo_files = [
        "project_report.pdf", "team_photo.jpg", "main.py",
        "backup.zip", "slides.pptx", "settings.json",
        "intro_video.mp4", "theme_song.mp3", "readme.txt",
        "logo.svg", "data_2024.csv", "archive.rar",
    ]
    for fname in demo_files:
        (demo_dir / fname).write_text(f"Demo: {fname}", encoding='utf-8')
    print(f"  创建 {len(demo_files)} 个演示文件")
    fa.organize(str(demo_dir))

    print("\n📌 重复文件检测")
    dup_a = demo_dir / "images" / "photo_backup.jpg"
    dup_b = demo_dir / "images" / "photo_copy.jpg"
    if dup_a.exists():
        dup_b.write_text(dup_a.read_text())
        print("  创建重复文件: photo_backup.jpg = photo_copy.jpg")
    fa.find_duplicates(str(demo_dir))

    # 4. 网页监控
    print("\n" + "=" * 60)
    print("  [3/4] 网页监控")
    print("=" * 60)
    wm = WebMonitor()

    print("\n📌 网页变化检测")
    test_url = "https://httpbin.org/html"
    wm.check(test_url)
    print("\n  再次检查同URL验证变化检测...")
    wm.check(test_url)

    # 5. Telegram Bot
    print("\n" + "=" * 60)
    print("  [4/4] Telegram Bot 概览")
    print("=" * 60)
    from automation.telegram_bot import TelegramBotRunner
    TelegramBotRunner.run_demo()

    # 总结
    print("\n" + "=" * 60)
    print("  🎉 全部演示完成！")
    print("=" * 60)
    print(f"""
项目已生成以下内容:

📁 AutoBot/
├── automation/       4个自动化模块
│   ├── excel_auto.py    Excel 批量处理
│   ├── file_auto.py     文件整理
│   ├── web_monitor.py   网页监控
│   └── telegram_bot.py  Telegram Bot
├── demo_data/        演示数据（自动生成）
├── output/           结果输出（报表、图表）
└── main.py           命令行入口

下一步:
  1. python main.py excel demo   # 体验 Excel 自动化
  2. 上传到 GitHub 作为作品
  3. 注册接单平台，投标时附上项目链接
""")


if __name__ == "__main__":
    run_full_demo()
