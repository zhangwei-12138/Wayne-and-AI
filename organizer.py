import os
import shutil

def organize_files():
    # 获取当前脚本所在目录
    current_dir = os.getcwd()

    # 定义要创建的文件夹
    folders = {
        "Documents": [".pdf", ".docx"],
        "Images": [".jpg", ".png", ".gif"],
        "Installers": [".zip", ".dmg"]
    }

    # 自动创建文件夹（不存在才创建）
    for folder in folders:
        folder_path = os.path.join(current_dir, folder)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

    count = 0  # 统计移动文件数量

    # 遍历当前目录所有文件
    for filename in os.listdir(current_dir):
        file_path = os.path.join(current_dir, filename)

        # 只处理文件，跳过文件夹
        if not os.path.isfile(file_path):
            continue

        # 获取文件后缀（小写）
        ext = os.path.splitext(filename)[-1].lower()

        # 判断属于哪一类
        moved = False
        for folder, extensions in folders.items():
            if ext in extensions:
                target_path = os.path.join(current_dir, folder, filename)

                # 移动文件
                shutil.move(file_path, target_path)
                count += 1
                moved = True
                break

    # 输出结果
    print(f"整理完成，共移动了 {count} 个文件")

if __name__ == "__main__":
    organize_files()