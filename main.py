# AutoBot - Python Automation Toolkit
# 一个多功能 Python 自动化工具箱，适合接单作品展示
#
# 功能:
#   excel   - Excel/CSV 批量数据处理与报表生成
#   file    - 文件自动整理、重命名、分类
#   web     - 网页内容变化监控
#   bot     - Telegram Bot 后台服务
#   demo    - 运行全部演示

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from automation.excel_auto import ExcelAutomator
from automation.file_auto import FileAutomator
from automation.web_monitor import WebMonitor
from automation.telegram_bot import TelegramBotRunner
from automation.demo import run_full_demo


def main():
    import argparse

    parser = argparse.ArgumentParser(description="AutoBot - Python Automation Toolkit")
    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    # excel 命令
    excel_parser = subparsers.add_parser("excel", help="Excel 批量处理")
    excel_parser.add_argument("action", choices=["report", "clean", "merge", "demo"],
                              help="操作类型")
    excel_parser.add_argument("--input", "-i", help="输入文件/目录")
    excel_parser.add_argument("--output", "-o", default="./output", help="输出目录")

    # file 命令
    file_parser = subparsers.add_parser("file", help="文件自动整理")
    file_parser.add_argument("action", choices=["organize", "rename", "cleanup", "demo"],
                             help="操作类型")
    file_parser.add_argument("--path", "-p", help="目标目录")
    file_parser.add_argument("--pattern", help="文件名匹配模式")

    # web 命令
    web_parser = subparsers.add_parser("web", help="网页监控")
    web_parser.add_argument("action", choices=["watch", "check", "demo"],
                            help="操作类型")
    web_parser.add_argument("--url", "-u", help="监控的网址")
    web_parser.add_argument("--interval", "-t", type=int, default=3600,
                            help="检查间隔（秒），默认1小时")

    # bot 命令
    bot_parser = subparsers.add_parser("bot", help="Telegram Bot")
    bot_parser.add_argument("action", choices=["start", "demo"],
                            help="操作类型")
    bot_parser.add_argument("--token", help="Telegram Bot Token")

    # demo 命令
    subparsers.add_parser("demo", help="运行完整演示")

    args = parser.parse_args()

    if args.command == "excel":
        ea = ExcelAutomator()
        if args.action == "demo":
            ea.run_demo()
        elif args.action == "report":
            ea.generate_report(args.input, args.output)
        elif args.action == "clean":
            ea.clean_data(args.input, args.output)
        elif args.action == "merge":
            ea.merge_files(args.input, args.output)

    elif args.command == "file":
        fa = FileAutomator()
        if args.action == "demo":
            fa.run_demo()
        elif args.action == "organize":
            fa.organize(args.path)
        elif args.action == "rename":
            fa.batch_rename(args.path, args.pattern)

    elif args.command == "web":
        wm = WebMonitor()
        if args.action == "demo":
            wm.run_demo()
        elif args.action == "check":
            wm.check(args.url)

    elif args.command == "bot":
        if args.action == "demo":
            TelegramBotRunner.run_demo()

    elif args.command == "demo":
        run_full_demo()

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
