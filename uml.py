#通过使用vscode来和git进行交互的时候
#先从官网上安装git（可能在vscode里面直接安装插件也是可以的，我还没有进行尝试）
#然后cmd中输入git --version来查看是否安装成功
#接着打开vscode可以发现sourse control里面不会弹出让你安装git的提示了
#而是会让你进行初始化仓库，这时候可以选择初始化
#进行后续操作的时候它会让你绑定github里面的用户名以及邮箱
#那么我们就可以在cmd或者vs的终端里面输入
#git config --global "SunnaSunna"来绑定用户名
#git config --global 3194017126@qq.com来绑定邮箱
#然后我们就可以进行后续的git操作了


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
        return "汪汪汪"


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