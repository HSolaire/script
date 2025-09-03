

import os

def list_all_files_and_dirs(root_path):
    """
    递归地遍历指定路径下的所有文件夹和文件，并打印它们的绝对路径。

    :param root_path: 要遍历的根目录路径
    """
    print(f"--- 开始遍历 {root_path} ---\n")
    # os.walk() 是一个生成器，会递归地遍历目录树
    # for循环的每一次迭代，root, dirs, files 分别代表：
    # root: 当前正在遍历的文件夹路径
    # dirs: 当前文件夹下所有子文件夹的名字（一个列表）
    # files: 当前文件夹下所有非文件夹的名字（一个列表）
    for root, dirs, files in os.walk(root_path):
        # 打印当前遍历到的文件夹路径
        # os.walk() 返回的 root 本身就是完整路径，所以直接打印
        print(f"文件夹: {root}")

        # 打印所有子文件夹的完整路径
        # 我们需要将子文件夹名与当前路径(root)拼接起来，得到完整路径
        for d in dirs:
            dir_path = os.path.join(root, d)
            # 这里我们只打印路径，os.walk会在后续的迭代中自动进入这些子文件夹
            # print(f"  子文件夹: {dir_path}")

        # 打印所有文件的完整路径
        # 我们需要将文件名与当前路径(root)拼接起来，得到完整路径
        for f in files:
            file_path = os.path.join(root, f)
            print(f"  文件: {file_path}")

        # 添加一个换行符，让输出更清晰
        if dirs or files:
            print()

if __name__ == "__main__":
    # 获取当前脚本所在的目录
    # 或者你可以指定任何你想遍历的路径，例如: target_path = "D:\Code"
    target_path = os.getcwd() 
    
    list_all_files_and_dirs(target_path)

