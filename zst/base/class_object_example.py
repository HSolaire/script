

# Python 类和对象操作示例

# --- 1. 类的定义 --- #
# 使用 `class` 关键字定义一个类。类名通常采用驼峰命名法。
# Python中所有类都隐式或显式地继承自 object。
class Dog:
    # --- 2. 构造函数 __init__ --- #
    # `__init__` 是一个特殊的初始化方法，当创建这个类的新实例时，它会被自动调用。
    # 它相当于Java中的构造函数。
    # 
    # --- 3. `self` 关键字 --- #
    # `self` 代表类的实例本身，必须是实例方法的第一个参数。
    # 它完全等同于Java中的 `this` 关键字。
    def __init__(self, name: str, age: int, breed: str):
        # --- 4. 实例属性 --- #
        # 这些是每个对象实例独有的变量，通过 `self.属性名` 来定义。
        self.name = name
        self.age = age
        self.breed = breed
        print(f"一只叫做 '{self.name}' 的{self.breed}出生了！")

    # --- 5. 实例方法 --- #
    # 类中定义的函数就是方法。第一个参数必须是 `self`。
    def bark(self):
        """狗叫的方法"""
        print(f"{self.name} 正在汪汪叫！")

    def celebrate_birthday(self):
        """年龄增长一岁"""
        self.age += 1
        print(f"祝 {self.name} 生日快乐！现在它 {self.age} 岁了。")

    # --- 6. 特殊方法 __str__ --- #
    # 当你尝试打印一个对象时，`__str__` 方法会被调用。
    # 它必须返回一个字符串，非常类似于Java中的 `toString()` 方法。
    def __str__(self) -> str:
        return f"Dog(名字: {self.name}, 年龄: {self.age}, 品种: {self.breed})"


# --- 7. 继承 --- #
# 将父类名放在子类名后的括号里，即可实现继承。
class GoldenRetriever(Dog):
    def __init__(self, name: str, age: int):
        # --- 8. 使用 super() 调用父类方法 --- #
        # 使用 `super().__init__()` 来调用父类的构造函数，完成父类属性的初始化。
        super().__init__(name, age, breed="金毛巡回犬")
        self.can_fetch = True  # 添加子类特有的属性

    # --- 9. 方法重写 --- #
    # 子类可以定义一个和父类同名的方法，从而覆盖父类的行为。
    def bark(self):
        print(f"{self.name} 正在温柔地嗷呜~")

    def fetch(self):
        """子类特有的方法"""
        print(f"{self.name} 开心地叼回了球！")


# --- 10. 对象的创建和使用 --- #
if __name__ == "__main__":
    print("--- 创建和使用基类对象 ---")
    # 创建对象（实例化），Python不需要 `new` 关键字。
    my_dog = Dog("旺财", 2, "中华田园犬")

    # 访问对象的属性
    print(f"{my_dog.name} 的年龄是 {my_dog.age} 岁。")

    # 调用对象的方法
    my_dog.bark()
    my_dog.celebrate_birthday()

    # 打印对象时，会自动调用 __str__ 方法
    print(f"打印对象: {my_dog}")

    print("\n--- 创建和使用子类对象 ---")
    my_retriever = GoldenRetriever("大黄", 3)

    # 调用被子类重写的方法
    my_retriever.bark()

    # 调用从父类继承来的方法
    my_retriever.celebrate_birthday()

    # 调用子类自己的方法
    my_retriever.fetch()

    # 打印子类对象，同样会调用继承来的 __str__ 方法
    print(f"打印子类对象: {my_retriever}")

