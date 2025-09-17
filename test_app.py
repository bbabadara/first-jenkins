from app import say_hello

def test_default():
    assert say_hello() == "Hello Jenkins!"

def test_name():
    assert say_hello("Alice") == "Hello Alice!"
