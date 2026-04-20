def add(a, b):
    # 错误1：故意写成减法
    return a - b

def multiply(a, b):
    # 错误2：没处理非数字
    return a * b

def divide(a, b):
    # 错误3：除零错误未处理
    return a / b

def max_three(x, y, z):
    # 错误4：逻辑错误，找不出真正最大值
    if x > y:
        return x
    elif y > z:
        return y
    else:
        return z

def get_positive(numbers):
    res = []
    for n in numbers:
        # 错误5：0也会被加进去
        if n >= 0:
            res.append(n)
    return res

class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def is_adult(self):
        # 错误6：成年判断错误
        return self.age > 20