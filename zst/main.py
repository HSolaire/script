from utils.file_utils import FileUtils
from entity.essay import Essay
import os

# file_path = '/'

base_file_path = r"D:\Code\2025\PyCharm\Script\zst\md\leetcode\lcof"
# base_file_path = r"D:\Code\2025\PyCharm\Script\zst\base"


def get_all_essay(dir_path: str) -> list[Essay]:
    essays = []
    for root, dirs, files in os.walk(dir_path):
        print(f"当前目录: {root}")
        for file in files:
            # print(file)
            if not file.endswith(".md"):
                continue

            file_path = os.path.join(root, file)
            print(f"文件: {file_path}")
            title = root.split(os.sep)[-1]
            content = file_utils.read_text_file(file_path)
            essay = Essay(title=title, content=content)
            essays.append(essay)

    return essays


if __name__ == '__main__':
    file_utils = FileUtils()
    essay_list = get_all_essay(base_file_path)
    print(essay_list)




    # content = file_utils.read_text_file(r"D:\Code\2025\PyCharm\Script\zst\md\leetcode\lcof\面试题03. 数组中重复的数字\README.md")
    # print(content)






# var = [x for x in os.listdir('.') if os.path.isdir(x)]
# print(var)
# for e in os.listdir('.'):
#     print(type(e))
