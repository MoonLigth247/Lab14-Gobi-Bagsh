"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import (
    check_accuracy,
    check_completeness,
    check_consistency,
    check_timeliness,
    check_uniqueness,
    check_validity,
    k_anonymity,
)


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

# --- Uniqueness (U2) ---
def test_u2_staff_id_conflict_is_found():
    rows = rows_of(
        row(staff_id="S10001", lastname="Бат", firstname="Болд"),
        row(staff_id="S10001", lastname="Дорж", firstname="Сүх", email="sukh@example.edu"),
    )
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u2_same_person_not_flagged_as_u2():
    # Яг ижил мөр биш ч ижил хүн ижил staff_id-тай бол U2 биш
    rows = rows_of(
        row(staff_id="S10001", room="304"),
        row(staff_id="S10001", room="305"),
    )
    assert check_uniqueness(rows) == []


# --- Completeness ---
def test_completeness_finds_missing_required_and_placeholder():
    rows = rows_of(
        row(email=""),
        row(room="мэдээлэл байхгvй"),
        row(ext_phone="0"),
    )
    assert [n for n, _ in check_completeness(rows)] == [2, 3, 4]


def test_completeness_allows_empty_optional_fields():
    rows = rows_of(row(ext_phone="", room=""))
    assert check_completeness(rows) == []


# --- Validity ---
def test_validity_finds_bad_email_future_hire_date_and_bad_room():
    rows = rows_of(
        row(email="a@b.edu; c@d.edu"),
        row(hire_date="2026-09-02"),
        row(room="30A"),
    )
    assert [n for n, _ in check_validity(rows)] == [2, 3, 4]


def test_validity_accepts_boundary_hire_date_and_valid_room():
    rows = rows_of(row(hire_date="2026-09-01", room="321а"))
    assert check_validity(rows) == []


def test_validity_skips_placeholder_values():
    # Completeness-тэй давхар тоолохгүй
    rows = rows_of(row(email="", ext_phone="0", room="-"))
    assert check_validity(rows) == []


# --- Consistency ---
def test_consistency_finds_latin_char_extra_space_and_bad_education():
    rows = rows_of(
        row(firstname="Tэмүүлэн"),
        row(lastname="Бат "),
        row(education="MSc"),
        row(job_title="Захирал"),
    )
    assert [n for n, _ in check_consistency(rows)] == [2, 3, 4, 5]


def test_consistency_accepts_hyphenated_cyrillic_name():
    rows = rows_of(row(lastname="Бат-Эрдэнэ", firstname="Оюун-Эрдэнэ"))
    assert check_consistency(rows) == []


# --- Accuracy ---
UNITS = {"U01": "Компьютерийн ухааны тэнхим", "U02": "Программ хангамжийн тэнхим"}


def test_accuracy_finds_unknown_unit_id_and_mismatched_name():
    rows = rows_of(
        row(unit_id="U99"),
        row(unit_id="U01", unit_name="Программ хангамжийн тэнхим"),
    )
    assert [n for n, _ in check_accuracy(rows, UNITS)] == [2, 3]


def test_accuracy_accepts_matching_unit():
    rows = rows_of(row(unit_id="U02", unit_name="Программ хангамжийн тэнхим"))
    assert check_accuracy(rows, UNITS) == []


# --- Timeliness ---
def test_timeliness_finds_stale_updated_at():
    rows = rows_of(row(updated_at="2024-08-31"))
    assert [n for n, _ in check_timeliness(rows)] == [2]


def test_timeliness_accepts_boundary_2024_09_01():
    rows = rows_of(row(updated_at="2024-09-01"))
    assert check_timeliness(rows) == []


# --- k-anonymity ---
def test_k_anonymity_returns_unique_qi_rows():
    rows = rows_of(
        row(unit_id="U01", job_title="Багш", education="Магистр"),
        row(unit_id="U01", job_title="Багш", education="Магистр"),
        row(unit_id="U02", job_title="Профессор", education="Доктор"),
    )
    assert k_anonymity(rows) == [4]
