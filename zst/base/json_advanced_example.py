# -*- coding: utf-8 -*-
"""
@author: hsc
@software: Pycharm
@file: json_advanced_example.py
@time: 2025/9/5
@desc: 本文件演示了Python中json模块的更高级用法，包括对象转字符串、处理自定义类以及泛型集合。
"""
import json
from typing import List

# ==============================================================================
# 1. Python对象 (字典/列表) 转 JSON 字符串 (序列化)
# ==============================================================================

# 这是一个Python字典，类似于Java中的Map
python_dict = {
    "name": "李四",
    "age": 35,
    "city": "上海",
    "skills": ["Java", "Python", "SQL"]
}

# 使用 json.dumps() 将Python对象转换为JSON字符串
# dumps 中的 "s" 代表 "string"
# indent=4 参数会让JSON字符串带缩进，格式更美观，便于阅读
# ensure_ascii=False 保证中文字符能被正确显示，而不是被转义为\uXXXX的形式
json_string_pretty = json.dumps(python_dict, indent=4, ensure_ascii=False)

print("--- 1. Python字典转为格式化的JSON字符串 ---")
print(json_string_pretty)
print("\n" + "="*50 + "\n")


# ==============================================================================
# 2. 处理自定义Python类 (Custom Class)
# ==============================================================================

# 定义一个User类，这类似于Java中的POJO (Plain Old Java Object)
class User:
    def __init__(self, name: str, email: str, age: int):
        self.name = name
        self.email = email
        self.age = age

    # 为了方便打印查看对象内容，我们重写 __repr__ 方法
    def __repr__(self):
        return f"User(name={self.name}, email={self.email}, age={self.age})"

# --- 2.1 序列化自定义对象 --- #

# 创建一个User对象实例
user_obj = User(name="王五", email="wangwu@example.com", age=28)

# 如果直接尝试序列化自定义对象，会失败并抛出 TypeError
# 因为json.dumps不知道如何处理一个不认识的User类型
try:
    json.dumps(user_obj)
except TypeError as e:
    print(f"--- 2.1 直接序列化自定义对象失败 ---\n错误: {e}\n")

# 正确的做法是提供一个转换函数给 `default` 参数
# 这个函数告诉json.dumps当遇到不认识的类型时该怎么办
# 最常见的方法就是将其转换为对象的 `__dict__` 属性，它包含了对象的所有实例变量
def object_to_dict(obj):
    return obj.__dict__

user_json_string = json.dumps(user_obj, default=object_to_dict, indent=4, ensure_ascii=False)
print("--- 2.2 序列化自定义对象成功 ---")
print(user_json_string)
print("\n" + "="*50 + "\n")


# --- 2.2 反序列化为自定义对象 --- #

# 假设我们有这样一个JSON字符串
user_json_from_api = '{\n    "name": "赵六",\n    "email": "zhaoliu@example.com",\n    "age": 40\n}'

# 第一步：先用 json.loads() 将其解析为通用的Python字典
user_dict = json.loads(user_json_from_api)

# 第二步：将字典传递给类的构造函数，创建User对象
# 这里的 **user_dict 是一种Python的语法糖，叫做“关键字参数解包”。
# 它等价于 User(name=user_dict['name'], email=user_dict['email'], age=user_dict['age'])
# 这是一种非常Pythonic和简洁的写法
user_obj_from_json = User(**user_dict)

print("--- 2.3 反序列化为自定义对象 ---")
print(f"反序列化得到的对象: {user_obj_from_json}")
print(f"对象的类型: {type(user_obj_from_json)}")
print("\n" + "="*50 + "\n")


# ==============================================================================
# 3. 处理泛型集合 (例如 List<User>)
# ==============================================================================

# --- 3.1 序列化对象列表 --- #

# 创建一个包含多个User对象的列表，类似于Java的 List<User>
users_list: List[User] = [
    User(name="用户A", email="a@test.com", age=21),
    User(name="用户B", email="b@test.com", age=33)
]

# 序列化列表时，`default` 参数会对列表中的每一个User对象生效
users_list_json = json.dumps(users_list, default=object_to_dict, indent=4, ensure_ascii=False)

print("--- 3.1 序列化对象列表 ---")
print(users_list_json)
print("\n" + "="*50 + "\n")


# --- 3.2 反序列化为对象列表 (处理泛型) --- #

# 假设我们从API获得了这样一个JSON数组字符串
users_list_json_from_api = '''
[
    {
        "name": "用户C",
        "email": "c@test.com",
        "age": 45
    },
    {
        "name": "用户D",
        "email": "d@test.com",
        "age": 29
    }
]
'''

# 第一步：同样，先将其解析为Python的列表，列表中的每个元素都是一个字典
list_of_dicts = json.loads(users_list_json_from_api)

# 第二步：遍历这个字典列表，用之前的方法为每个字典创建一个User对象
# 这就是Python处理 "泛型反序列化" 的典型方式：先解析为基础结构，再手动转换
# 列表推导式 (List Comprehension) 是完成这个任务的最高效、最Pythonic的方式
users_list_from_json: List[User] = [User(**user_data) for user_data in list_of_dicts]

print("--- 3.2 反序列化为对象列表 ---")
print(f"反序列化得到的对象列表: {users_list_from_json}")
print(f"列表中第一个元素的类型: {type(users_list_from_json[0])}")

# Java开发者请注意：
# 在Python中，我们不需要像Java的Jackson那样使用 `new TypeReference<List<User>>(){}` 
# 这种复杂的语法来处理泛型。Python的动态性使得这个过程分为两步：
# 1. `json.loads()`: JSON -> List[Dict]
# 2. 列表推导式: List[Dict] -> List[User]
# 这种方式更加直观和灵活.
