"""
文件整理器 —— 自动把乱糟糟的文件按类型分进子文件夹
用法：python organizer.py
类比：像垃圾分类，塑料瓶扔蓝色桶、废纸扔黄色桶
"""
import os       # 操作文件和文件夹的"工具箱"
import shutil   # 移动文件的"搬运工"

# --- 第 1 步：设定规则 ---
# 字典就像一张对照表：左边是文件夹名，右边是该收哪些后缀
RULES = {
    "图片": [".jpg", ".png", ".gif", ".bmp"],
    "文档": [".docx", ".pdf", ".txt", ".md"],
    "表格": [".xlsx", ".csv"],
    "代码": [".py", ".html", ".js", ".json"],
}

# --- 第 2 步：整理 ---
folder = "乱糟糟的文件夹"  # 要整理的目标文件夹

for filename in os.listdir(folder):         # 遍历文件夹里每个文件
    _, ext = os.path.splitext(filename)     # 拆出后缀名，比如 .jpg
    if not ext:                             # 没后缀？跳过
        continue

    # 找这个后缀属于哪个分类
    target = "其他"                         # 默认放进"其他"
    for category, exts in RULES.items():    # 翻对照表
        if ext.lower() in exts:             # 匹配到了！
            target = category
            break

    # 创建子文件夹（如果还没有的话）
    target_dir = os.path.join(folder, target)
    os.makedirs(target_dir, exist_ok=True)

    # 搬家！
    src = os.path.join(folder, filename)
    dst = os.path.join(target_dir, filename)
    shutil.move(src, dst)                   # 像搬箱子一样移过去
    print(f"已整理：{filename}  →  {target}/")

print("\n搞定！文件夹已经整整齐齐了。")
