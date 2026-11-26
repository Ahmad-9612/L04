from exercise2 import is_passing, is_valid_password, clamp

def test_is_passing():
    assert is_passing(5) is True
    assert is_passing(4) is False

def test_is_valid_password():
    assert is_valid_password("abcdefg1") is True
    assert is_valid_password("abc1") is False

def test_clamp():
    assert clamp(15, 0, 10) == 10
    assert clamp(-5, 0, 10) == 0
    assert clamp(6, 0, 10) == 6
