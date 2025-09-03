

# Python中的泛型使用示例
# 导入TypeVar，用于定义泛型类型
# 导入List，用于类型提示，表示一个列表
from typing import TypeVar, List

# 1. 定义一个泛型类型 T
# TypeVar('T') 创建了一个名为 T 的类型变量。
# 这就像在Java中声明 <T> 一样，它是一个占位符，可以是任何类型。
T = TypeVar('T')

# 2. 定义一个函数，该函数接收一个类型为 T 的项目和数量，返回一个包含 T 类型元素的列表
# -> List[T] 表示函数返回的是一个列表，列表中的元素都是 T 类型。
# 这类似于Java中的 public <T> List<T> create_list_of(T item, int count) { ... }
def create_list_of(item: T, count: int) -> List[T]:
    """
    创建一个包含指定项目重复N次的列表。
    :param item: 任何类型的对象
    :param count: 重复的次数
    :return: 一个包含重复项目的列表
    """
    return [item] * count

# 为了更好地演示，我们定义一个自定义类
class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    # __repr__ 方法让对象在被打印时输出更友好的信息
    def __repr__(self) -> str:
        return f"Person(name='{self.name}', age={self.age})"

# 3. 演示如何使用上面的泛型函数
if __name__ == "__main__":
    # a. 使用整数类型
    int_list = create_list_of(1, 5)
    print(f"整数列表: {int_list}")
    print(f"第一个元素的类型: {type(int_list[0])}\n")

    # b. 使用字符串类型
    str_list = create_list_of("hello", 3)
    print(f"字符串列表: {str_list}")
    print(f"第一个元素的类型: {type(str_list[0])}\n")

    # c. 使用自定义对象类型
    person_object = Person("张三", 30)
    person_list = create_list_of(person_object, 2)
    print(f"自定义对象列表: {person_list}")
    print(f"第一个元素的类型: {type(person_list[0])}\n")

    # 静态类型检查器（如 mypy）可以根据上下文推断出T的具体类型，
    # 从而提供更好的代码提示和错误检查。
    # 例如，IDE会知道 int_list 是 List[int]，str_list 是 List[str]。

