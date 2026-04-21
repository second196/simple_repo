# 食品基类
class Food:
    def __init__(self, name, price):
        self.name = name
        self.price = price


    def cook(self):
        raise NotImplementedError("子类必须实现 cook 方法")

    def get_price(self):
        return self.price


# 中餐类
class ChineseFood(Food):
    def __init__(self, name, price, spicy):
        super().__init__(name, price)
        self.spicy = spicy  # 是否辣

    def cook(self):
        return f"中式烹饪：{self.name}"


# 西餐类
class WesternFood(Food):
    def __init__(self, name, price, cooked):
        super().__init__(name, price)
        self.cooked = cooked  # 熟度

    def cook(self):
        return f"西式烹饪：{self.name}"


# ==================== 具体菜品 ====================

# 牛排
class Steak(WesternFood):
    def __init__(self):
        super().__init__("牛排", 88, "半熟")

# 汉堡
class Burger(WesternFood):
    def __init__(self):
        super().__init__("汉堡", 35, "全熟")

# 水煮鱼
class BoiledFish(ChineseFood):
    def __init__(self):
        super().__init__("水煮鱼", 58, True)

# 宫保鸡丁
class KungPaoChicken(ChineseFood):
    def __init__(self):
        super().__init__("宫保鸡丁", 42, True)


# ==================== 餐厅点餐系统 ====================
class Restaurant:
    def __init__(self):
        self.order_list = []

    # 加菜
    def add_food(self, food):
        self.order_list.append(food)

    # 计算总价
    def total_price(self):
        total = 0
        for food in self.order_list:
            total += food.get_price()
        return total

    # 展示订单
    def show_order(self):
        res = "订单：\n"
        for f in self.order_list:
            res += f"- {f.name} ￥{f.price}\n"
        return res