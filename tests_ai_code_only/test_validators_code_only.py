from validators import is_valid_email, password_strength


def test_code_only_email_valid():
    assert is_valid_email("user@example.com") is True


def test_code_only_email_missing_at():
    assert is_valid_email("userexample.com") is False


def test_code_only_email_test_domain():
    assert is_valid_email("user@test.com") is False


def test_code_only_password_weak():
    assert password_strength("123") == "weak"


def test_code_only_password_medium():
    assert password_strength("abcdefgh") == "medium"


def test_code_only_password_strong():
    assert password_strength("abcd1234") == "strong"
