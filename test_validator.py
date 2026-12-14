from validator import is_valid_password
from validator import is_valid_username
from validator import is_valid_email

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

def test_valid_email():
    assert is_valid_email("test@test.com")

def test_invalid_email():
    assert not is_valid_email("test.com")

def test_invalid_email_2():
    assert not is_valid_email("test@test")

def test_empty_email():
    assert not is_valid_email("")