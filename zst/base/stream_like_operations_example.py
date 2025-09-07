# -*- coding: utf-8 -*-
"""
@author: hsc
@software: Pycharm
@file: stream_like_operations_example.py
@time: 2025/9/5
@desc: 本文件旨在帮助Java开发者理解Python中如何实现类似Java Stream的流式数据处理。
"""

from functools import reduce

# 准备一个基础数据列表
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("="*20 + " 场景一: 筛选偶数，并将其平方 " + "="*20)

# --- Java Stream 的写法 ---
# /*
# List<Integer> result = numbers.stream()
#                               .filter(n -> n % 2 == 0)      // 筛选
#                               .map(n -> n * n)             // 转换
#                               .collect(Collectors.toList()); // 收集
# // result: [4, 16, 36, 64, 100]
# */

# --- Python 方法一: 列表推导式 (List Comprehension) --- (最推荐，最Pythonic)
# 这是Python中最流行、最简洁的写法，将 filter 和 map 的操作融合在一行代码里。
# 语法: [ <对item做的操作> for <item> in <列表> if <筛选条件> ]
result_comprehension = [n * n for n in numbers if n % 2 == 0]

print("\n--- 方法1: 使用列表推导式 ---")
print(f"结果: {result_comprehension}")


# --- Python 方法二: 使用内置的 map() 和 filter() 函数 ---
# 这种方式更接近函数式编程，也更像Java Stream的链式调用，但通常代码会比列表推导式长。
# 1. filter() 函数用于筛选，它返回一个迭代器 (iterator)，而不是一个列表。这是一种惰性求值，和Java Stream类似。
filtered_iterator = filter(lambda n: n % 2 == 0, numbers)

# 2. map() 函数用于转换，它也返回一个迭代器。
mapped_iterator = map(lambda n: n * n, filtered_iterator)

# 3. list() 函数是最终的“收集”操作，它会遍历迭代器并创建一个新的列表。
result_functional = list(mapped_iterator)

print("\n--- 方法2: 使用map和filter函数 ---")
print(f"结果: {result_functional}")

# 你也可以将它们写在一行，但可读性可能会下降
result_functional_oneline = list(map(lambda n: n * n, filter(lambda n: n % 2 == 0, numbers)))
print(f"(单行形式): {result_functional_oneline}")


print("\n" + "="*20 + " 场景二: 计算所有数字的总和 (Reduce操作) " + "="*20)

# --- Java Stream 的写法 ---
# /*
# int sum = numbers.stream().reduce(0, (a, b) -> a + b);
# // 或者更简单: int sum = numbers.stream().mapToInt(Integer::intValue).sum();
# */

# --- Python 方法一: 使用内置的 sum() 函数 --- (最推荐)
# Python为很多常见的reduce操作提供了内置函数，比如 sum(), max(), min(), all(), any()
sum_builtin = sum(numbers)
print("\n--- 方法1: 使用内置sum()函数 ---")
print(f"总和: {sum_builtin}")

# --- Python 方法二: 使用 functools.reduce() ---
# 这完全对应Java的reduce操作，但通常只有在逻辑比简单求和更复杂时才需要使用它。
# 需要从 functools 模块导入 reduce
# 语法: reduce(<聚合函数>, <列表>, [初始值])
sum_reduce = reduce(lambda a, b: a + b, numbers)
print("\n--- 方法2: 使用functools.reduce ---")
print(f"总和: {sum_reduce}")


print("\n" + "="*20 + " 总结与对比 " + "="*20)
print("1. 简洁性: 对于 map + filter 的组合，列表推导式通常比Java Stream更简洁。")
print("2. 惰性求值: `map()`和`filter()`函数返回迭代器，是惰性求值的，行为上最像Java Stream。")
print("   而列表推导式会立即生成整个列表，占用更多内存。")
print("3. 生成器表达式: 如果数据量巨大，可以使用生成器表达式 `(n * n for n in numbers if n % 2 == 0)`，")
print("   它会创建一个迭代器，行为和 `map(filter(...))` 一致，但语法更像列表推导式，兼具简洁和高效。")
print("4. Pythonic: 在Python社区，列表推导式被认为是处理这类任务最地道(Pythonic)的方式。")
