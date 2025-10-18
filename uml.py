class Animal:
    def __init__(self, name: str, age: int):
        self._name = name  # 私有属性 name
        self._age = age  # 私有属性 age

    def speak(self) -> str:
        """公有方法 speak，返回字符串"""
        return "Animal"


class Dog(Animal):
    def __init__(self, name: str, age: int):
        super().__init__(name, age)  # 调用父类构造函数

    def speak(self) -> str:
        """重写父类的speak方法"""
        return "汪汪"


class Cat(Animal):
    def __init__(self, name: str, age: int):
        super().__init__(name, age)  # 调用父类构造函数

    def speak(self) -> str:
        """重写父类的speak方法"""
        return "miaomiao"


# 测试代码（对应Java的main方法）
if __name__ == "__main__":
    # 创建对象（参数顺序与Java代码对应）
    animal = Animal("a", 1)  # 对应：new Animal("a", age:1)
    dog = Dog("d", 2)  # 对应：new Dog(name:"d", age:2)
    cat = Cat("c", 3)  # 对应：new Cat(name:"c", age:3)

    # 调用speak方法（输出顺序与Java相同）
    print(animal.speak())  # 输出：Animal
    print(dog.speak())  # 输出：汪汪
    print(cat.speak())  # 输出：miaomiao