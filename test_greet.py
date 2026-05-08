from greet import greet


def test_greet_default():
    assert greet() == "Hello, World!"


def test_greet_with_name():
    assert greet("Alice") == "Hello, Alice!"


def test_greet_empty_name():
    assert greet("") == "Hello, World!"


def test_greet_whitespace_name():
    assert greet("   ") == "Hello, World!"
