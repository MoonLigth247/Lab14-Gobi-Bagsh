from validators import is_valid_email, password_strength


# --- is_valid_email тестүүд (спецификацийн дагуу) ---

def test_valid_email_standard():
    assert is_valid_email("bold@example.com") is True


def test_valid_email_short_domain():
    assert is_valid_email("a@b.co") is True


def test_valid_email_subdomain():
    assert is_valid_email("user.name@mail.edu.mn") is True


def test_invalid_email_no_at():
    assert is_valid_email("userexample.com") is False


def test_invalid_email_empty():
    assert is_valid_email("") is False


def test_invalid_email_multiple_at():
    # Спецификаци 1: '@' тэмдэгт яг НЭГ байх ёстой
    assert is_valid_email("a@b@c.com") is False


def test_invalid_email_no_dot_in_domain():
    # Спецификаци 2: '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой
    assert is_valid_email("user@localhost") is False


def test_invalid_email_dot_only_before_at():
    # Спецификаци 2: '@' өмнөх '.' биш, дараах хэсэгт '.' байх ёстой
    assert is_valid_email("first.last@domain") is False


def test_invalid_email_empty_local_part():
    # Спецификаци 3: '@'-ийн өмнөх хэсэг хоосон биш байх ёстой
    assert is_valid_email("@example.com") is False


def test_invalid_email_test_domain_lowercase():
    # Спецификаци 4: test.com домэйныг хүлээж авахгүй
    assert is_valid_email("user@test.com") is False


def test_invalid_email_test_domain_uppercase():
    # Спецификаци 4 (тодорхойгүй хэсэг): том үсгээр бичигдсэн TEST.COM домэйныг мөн хүлээж авахгүй
    assert is_valid_email("A@TEST.COM") is False


# --- password_strength тестүүд ---

def test_password_weak_short():
    assert password_strength("abc12") == "weak"


def test_password_weak_boundary_7():
    assert password_strength("a1b2c3d") == "weak"


def test_password_medium_letters_only():
    assert password_strength("abcdefgh") == "medium"


def test_password_medium_digits_only():
    assert password_strength("12345678") == "medium"


def test_password_strong_boundary_8():
    assert password_strength("abcd1234") == "strong"


def test_password_strong_with_special_chars():
    assert password_strength("Pass@2026!") == "strong"
