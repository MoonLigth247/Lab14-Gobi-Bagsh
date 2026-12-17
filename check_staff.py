#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


REQUIRED_FIELDS = (
    "staff_id", "lastname", "firstname", "unit_id", "unit_name",
    "job_title", "education", "email", "hire_date", "updated_at",
)
OPTIONAL_FIELDS = ("ext_phone", "room")

ALLOWED_JOB_TITLES = {
    "Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш",
    "Мэргэжилтэн", "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч",
    "Инженер", "Менежер",
}
ALLOWED_EDUCATIONS = {"Бакалавр", "Магистр", "Доктор"}

PLACEHOLDER_RE = re.compile(r"^(?:-|0|мэдээлэл\s+байхг[үvу]й)$", re.IGNORECASE)
STAFF_ID_RE = re.compile(r"^S\d{5}$")
EMAIL_RE = re.compile(r"^[^@\s,;]+@[^@\s,;]+\.[^@\s,;]+$")
EXT_PHONE_RE = re.compile(r"^\d{4}$")
ROOM_RE = re.compile(r"^\d{3}[а-яөүё]?$")
CYRILLIC_NAME_RE = re.compile(r"^[А-ЯӨҮЁа-яөүё-]+$")
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
STALE_BEFORE = date(2024, 9, 1)


def _is_placeholder(val):
    """Хоосон, зөвхөн зай, '-', '0', 'мэдээлэл байхгүй' (үсгийн алдаатай хувилбар орно) эсэх."""
    if val is None:
        return True
    s = val.strip()
    return s == "" or bool(PLACEHOLDER_RE.match(s))


def _is_explicit_placeholder(val):
    """Нэмэлт талбарт хоосон биш боловч утгагүй орлуулагч (' ', '-', '0', 'мэдээлэл байхгүй') байгаа эсэх."""
    if not val:
        return False
    s = val.strip()
    return s == "" or bool(PLACEHOLDER_RE.match(s))


def _parse_iso_date(val):
    if not val or not ISO_DATE_RE.match(val):
        return None
    try:
        return date.fromisoformat(val)
    except ValueError:
        return None


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    """U1: яг ижил мөр. U2: нэг staff_id өөр овог/нэртэй хүнд олгогдсон."""
    found = []
    seen = set()
    seen_ids = {}
    for n, r in rows:
        key = tuple(r.values())
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
        seen.add(key)

        sid = r.get("staff_id", "")
        person = (r.get("lastname", ""), r.get("firstname", ""))
        if sid and sid in seen_ids and seen_ids[sid] != person:
            found.append((n, f"U2 staff_id давхар олголт ({sid})"))
        if sid and sid not in seen_ids:
            seen_ids[sid] = person
    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    """K1: заавал талбар дутуу/орлуулагч. K2: нэмэлт талбарт орлуулагч утга."""
    found = []
    for n, r in rows:
        for col in REQUIRED_FIELDS:
            if _is_placeholder(r.get(col, "")):
                found.append((n, f"K1 заавал талбар дутуу ({col})"))
        for col in OPTIONAL_FIELDS:
            if _is_explicit_placeholder(r.get(col, "")):
                found.append((n, f"K2 нэмэлт талбарт орлуулагч ({col}={r.get(col)!r})"))
    return found


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    """V1-V6: утга байгаа үед формат, төрөл, муж шалгах."""
    found = []
    for n, r in rows:
        sid = r.get("staff_id", "")
        if not _is_placeholder(sid) and not STAFF_ID_RE.match(sid):
            found.append((n, f"V1 staff_id буруу формат ({sid})"))

        email = r.get("email", "")
        if not _is_placeholder(email) and not EMAIL_RE.match(email):
            found.append((n, f"V2 email буруу формат эсвэл олон хаяг ({email})"))

        ext_phone = r.get("ext_phone", "")
        if ext_phone and not _is_explicit_placeholder(ext_phone) and not EXT_PHONE_RE.match(ext_phone):
            found.append((n, f"V3 ext_phone буруу формат ({ext_phone})"))

        room = r.get("room", "")
        if room and not _is_explicit_placeholder(room) and not ROOM_RE.match(room):
            found.append((n, f"V4 room буруу формат ({room})"))

        hire_raw = r.get("hire_date", "")
        if not _is_placeholder(hire_raw):
            hd = _parse_iso_date(hire_raw)
            if hd is None:
                found.append((n, f"V5 hire_date буруу формат ({hire_raw})"))
            elif hd > AS_OF:
                found.append((n, f"V5 hire_date ирээдүйн огноо ({hire_raw} > {AS_OF})"))

        upd_raw = r.get("updated_at", "")
        if not _is_placeholder(upd_raw) and _parse_iso_date(upd_raw) is None:
            found.append((n, f"V6 updated_at буруу формат ({upd_raw})"))
    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    """C1: нэрэнд латин/буруу тэмдэгт. C2: нэрэнд илүү зай. C3: job_title. C4: education."""
    found = []
    for n, r in rows:
        for col in ("lastname", "firstname"):
            val = r.get(col, "")
            if _is_placeholder(val):
                continue
            stripped = val.strip()
            if val != stripped or "  " in val or " " in stripped:
                found.append((n, f"C2 {col} илүү зайтай ({val!r})"))
            if not CYRILLIC_NAME_RE.match(stripped.replace(" ", "")):
                found.append((n, f"C1 {col} латин эсвэл зөвшөөрөгдөөгүй тэмдэгттэй ({val!r})"))

        jt = r.get("job_title", "")
        if not _is_placeholder(jt) and jt not in ALLOWED_JOB_TITLES:
            found.append((n, f"C3 job_title жагсаалтад байхгүй ({jt!r})"))

        edu = r.get("education", "")
        if not _is_placeholder(edu) and edu not in ALLOWED_EDUCATIONS:
            found.append((n, f"C4 education ангилал зөрүүтэй ({edu!r})"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    """A1: unit_id лавлахад байхгүй. A2: unit_name нь units.csv-тэй таарахгүй."""
    found = []
    for n, r in rows:
        uid = r.get("unit_id", "")
        uname = r.get("unit_name", "")
        if _is_placeholder(uid):
            continue
        if uid not in units:
            found.append((n, f"A1 unit_id лавлахад байхгүй ({uid})"))
        elif not _is_placeholder(uname) and uname != units[uid]:
            found.append((n, f"A2 unit_name таарахгүй ({uid}: {uname!r} != {units[uid]!r})"))
    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    """T1: updated_at нь 2024-09-01-ээс өмнө бол хуучирсан."""
    found = []
    for n, r in rows:
        upd = _parse_iso_date(r.get("updated_at", ""))
        if upd is not None and upd < STALE_BEFORE:
            found.append((n, f"T1 updated_at хуучирсан ({upd})"))
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    counts = Counter(tuple(r.get(k, "") for k in qi) for _, r in rows)
    return [n for n, r in rows if counts[tuple(r.get(k, "") for k in qi)] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
