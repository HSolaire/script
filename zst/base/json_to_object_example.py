# -*- coding: utf-8 -*-
"""
@author: hsc
@software: Pycharm
@file: json_to_object_example.py
@time: 2025/9/4 
"""
import json

# 1. 定义一个JSON格式的字符串
# 在Python中，通常使用三引号（'''或"""）来创建多行字符串。
# 这在表示复杂的JSON结构时特别有用。
# 这个JSON字符串代表一个用户对象，包含姓名、年龄、城市、技能列表和一个表示是否有工作的布尔值。
json_string = """
{
    "name": "张三",
    "age": 30,
    "isStudent": false,
    "courses": [
        {"title": "历史", "credits": 3},
        {"title": "数学", "credits": 4}
    ]
}
"""

# 2. 使用 json.loads() 将JSON字符串转换为Python对象
# json.loads() 中的 "s" 代表 "string"，表示从字符串加载JSON。
# 这个函数会解析JSON字符串，并根据JSON的数据类型自动转换为相应的Python数据类型：
# - JSON对象 (e.g., {"key": "value"}) -> Python字典 (dict)
# - JSON数组 (e.g., [1, "apple", true]) -> Python列表 (list)
# - JSON字符串 -> Python字符串 (str)
# - JSON数字 -> Python整数 (int) 或浮点数 (float)
# - JSON布尔值 (true/false) -> Python布尔值 (True/False)
# - JSON null -> Python None
try:
    python_object = json.loads(json_string)

    # 3. 打印转换后的Python对象及其类型
    # 你会看到输出是一个标准的Python字典。
    print("转换后的Python对象:")
    print(python_object)
    print("\n对象类型:", type(python_object))

    # 4. 像操作普通Python字典一样访问数据
    # 这就像在Java中使用Map.get("key")，但Python的语法更简洁。
    print("\n访问数据:")
    name = python_object["name"]
    age = python_object.get("age")  # 使用.get()是更安全的方式，如果键不存在，它会返回None而不是抛出异常
    courses = python_object["courses"]

    print(f"姓名: {name}")
    print(f"年龄: {age}")
    print(f"是否是学生: {python_object['isStudent']}")

    # 遍历课程列表，这是一个列表，其中每个元素都是一个字典
    print("\n课程列表:")
    for course in courses:
        print(f"  - 课程: {course['title']}, 学分: {course['credits']}")

except json.JSONDecodeError as e:
    # 如果JSON字符串格式不正确，json.loads()会抛出JSONDecodeError异常
    print(f"JSON解析错误: {e}")

# ==============================================================================
# 与Java的对比 (帮助理解)
# ==============================================================================
# 在Java中，你通常需要一个像Jackson或Gson这样的库来完成这个任务。
#
# // Java (使用Jackson库)
# /*
# ObjectMapper objectMapper = new ObjectMapper();
# String json = "{\"name\":\"张三\",\"age\":30}";
# try {
#     // 通常需要定义一个User类来映射
#     // User user = objectMapper.readValue(json, User.class);
#     // 或者，如果不想创建类，可以映射到一个Map
#     Map<String, Object> userMap = objectMapper.readValue(json, new TypeReference<Map<String, Object>>(){});
#     System.out.println(userMap.get("name"));
# } catch (JsonProcessingException e) {
#     e.printStackTrace();
# }
# */
#
# Python的优势在于其内置的json库和动态类型特性，使得这个过程通常更直接、代码更少。
# 你不需要预先定义一个类来匹配JSON结构（除非你希望这样做以获得更强的类型约束和代码提示）。
# 直接转换成字典和列表通常足够灵活和方便。
# ==============================================================================
