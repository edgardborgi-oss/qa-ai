from validator import is_valid_password
from validator import is_valid_username

def test_valid():
    assert is_valid_password("secret123")

def test_too_short():
    assert not is_valid_password("abc1")

def test_empty():
    assert not is_valid_password("")

def test_no_digits_password():
    assert not is_valid_password("secret")

def test_no_digits_username():
    assert not is_valid_username("user")

def test_valid_username():
    assert is_valid_username("user123")

def test_too_short_username():
    assert not is_valid_username("usr")

