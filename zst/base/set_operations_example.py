

# Python 集合(set)基本操作示例

# 1. 创建集合
# 集合中的元素是唯一的，重复的元素会自动被忽略
print("--- 1. 创建集合 ---")
set_from_literal = {1, 2, 3, 3, 4, 5}  # 使用花括号直接创建
print(f"从字面量创建的集合: {set_from_literal}")

# 从列表创建集合，可以快速去除列表中的重复项
list_with_duplicates = ['a', 'b', 'c', 'a', 'd']
set_from_list = set(list_with_duplicates)
print(f"从列表创建的集合: {set_from_list}")

# 创建一个空集合必须使用 set()，因为 {} 创建的是一个空字典
empty_set = set()
print(f"创建的空集合: {empty_set}")
print("-" * 20 + "\n")


# 2. 添加元素
print("--- 2. 添加元素 ---")
my_set = {'apple', 'banana', 'cherry'}
print(f"原始集合: {my_set}")
# 使用 .add() 添加单个元素
my_set.add('orange')
print(f"add('orange')后: {my_set}")
# 添加一个已存在的元素，集合不会有任何变化
my_set.add('apple')
print(f"add('apple')后: {my_set}")

# 使用 .update() 添加多个元素（参数可以是列表、元组、另一个集合等）
my_set.update(['mango', 'grape', 'banana'])
print(f"update(['mango', 'grape', 'banana'])后: {my_set}")
print("-" * 20 + "\n")


# 3. 删除元素
print("--- 3. 删除元素 ---")
print(f"当前集合: {my_set}")
# 使用 .remove() 删除指定元素，如果元素不存在会引发KeyError异常
my_set.remove('mango')
print(f"remove('mango')后: {my_set}")
# try:
#     my_set.remove('non_existent')
# except KeyError as e:
#     print(f"remove一个不存在的元素会报错: {e}")

# 使用 .discard() 删除指定元素，如果元素不存在不会报错
my_set.discard('grape')
print(f"discard('grape')后: {my_set}")
my_set.discard('non_existent') # 不会报错
print(f"discard一个不存在的元素后: {my_set}")

# 使用 .pop() 随机删除并返回一个元素，因为集合是无序的
popped_item = my_set.pop()
print(f"pop()弹出的元素: {popped_item}")
print(f"pop()后的集合: {my_set}")

# 使用 .clear() 清空集合
my_set.clear()
print(f"clear()后的集合: {my_set}")
print("-" * 20 + "\n")


# 4. 集合运算
print("--- 4. 集合运算 ---")
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}
print(f"集合A: {set_a}")
print(f"集合B: {set_b}")

# 并集 (Union): 返回一个新集合，包含A和B中的所有元素
union_set = set_a.union(set_b)  # 方法
union_set_op = set_a | set_b      # 操作符
print(f"并集 (union): {union_set}")
print(f"并集 (|): {union_set_op}")

# 交集 (Intersection): 返回一个新集合，包含同时存在于A和B中的元素
intersection_set = set_a.intersection(set_b)
intersection_set_op = set_a & set_b
print(f"交集 (intersection): {intersection_set}")
print(f"交集 (&): {intersection_set_op}")

# 差集 (Difference): 返回一个新集合，包含在A中但不在B中的元素
difference_set = set_a.difference(set_b)
difference_set_op = set_a - set_b
print(f"差集 (A-B): {difference_set}")

# 对称差集 (Symmetric Difference): 返回一个新集合，包含所有仅存在于A或B中，但不是同时存在的元素
symmetric_diff_set = set_a.symmetric_difference(set_b)
symmetric_diff_set_op = set_a ^ set_b
print(f"对称差集 (^): {symmetric_diff_set_op}")
print("-" * 20 + "\n")


# 5. 其他常用操作
print("--- 5. 其他常用操作 ---")
set_c = {10, 20, 30}
# 成员测试 (in)
print(f"20 是否在 {set_c} 中? {20 in set_c}")
print(f"99 是否在 {set_c} 中? {99 in set_c}")

# 获取集合大小
print(f"集合 {set_c} 的大小是: {len(set_c)}")

# 遍历集合
print(f"遍历集合 {set_from_literal}:")
for item in set_from_literal:
    print(item, end=' ')
print()
