from exercise3 import average, first_word, percent

def test_average():
    assert average([]) == 0
    assert average([2, 4, 6]) == 4

def test_first_word():
    assert first_word("") == ""
    assert first_word("hello world") == "hello"

def test_percent():
    assert percent(5, 0) == 0
    assert percent(25, 100) == 25
