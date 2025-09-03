import os

# print(os.path.abspath("."))

# # 创建目录
# os.mkdir('/Users/michael/testdir')
#
# # 删除目录
# os.rmdir('/Users/michael/testdir')


var = [x for x in os.listdir('.') if os.path.isdir(x)]
print(var)
