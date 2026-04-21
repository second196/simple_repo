from simple_code import (
    Restaurant,
    Steak,
    Burger,
    BoiledFish,
    KungPaoChicken
)

def test_order_system():
    # 初始化餐厅
    restaurant = Restaurant()

    # 加菜
    s = Steak()
    b = Burger()
    f = BoiledFish()
    k = KungPaoChicken()

    restaurant.add_food(s)
    restaurant.add_food(b)
    restaurant.add_food(f)
    restaurant.add_food(k)

    # 测试总价
    total = restaurant.total_price()
    assert total == 88+35+58+42

    # 测试烹饪方法
    assert s.cook() == "西式烹饪：牛排"
    assert b.cook() == "西式烹饪：汉堡"
    assert f.cook() == "中式烹饪：水煮鱼"
    assert k.cook() == "中式烹饪：宫保鸡丁"

def test_restaurant_show_order():
    r = Restaurant()
    r.add_food(Burger())
    text = r.show_order()
    assert "汉堡" in text