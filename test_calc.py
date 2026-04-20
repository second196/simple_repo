# test_calc.py
from simple_code import add, multiply, divide, max_three, get_positive, User

def test_add():
    assert add(2, 3) == 5

def test_multiply():
    assert multiply(4, 5) == 20

def test_divide():
    assert divide(10, 2) == 5

def test_divide_by_zero():
    try:
        divide(1, 0)
        assert False
    except ZeroDivisionError:
        assert True

def test_max_three():
    assert max_three(1, 3, 2) == 3
    assert max_three(10, 5, 8) == 10
    assert max_three(-1, -5, 0) == 0

def test_get_positive():
    assert get_positive([1, -2, 3, 0, -5]) == [1, 3]

def test_user_is_adult():
    u = User("Tom", 18)
    assert not u.is_adult()

    u2 = User("Jerry", 19)
    assert u2.is_adult()

    u3 = User("Mike", 20)
    assert u3.is_adult()