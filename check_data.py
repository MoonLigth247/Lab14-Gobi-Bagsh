#!/usr/bin/env python3
"""
Лаб 14, Ажил 4: Synthetic хэрэглэгчийн өгөгдлийн чанар шалгах скрипт.
Хэрэглээ: python3 check_data.py users.csv
Толгой мөр = 1, өгөгдлийн эхний мөр = 2.
"""
import csv
import re
import sys
from collections import defaultdict

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
REQUIRED_COLS = ("name", "email", "age", "country", "role")


def check_csv(path):
    issues = []
    email_rows = defaultdict(list)
    row_count = 0

    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for line_no, row in enumerate(reader, start=2):
            row_count += 1
            for col in REQUIRED_COLS:
                val = (row.get(col) or "").strip()
                if not val:
                    issues.append(f"Мөр {line_no}: '{col}' талбар хоосон")

            email = (row.get("email") or "").strip()
            if email:
                if not EMAIL_RE.match(email):
                    issues.append(f"Мөр {line_no}: email='{email}' — буруу формат")
                email_rows[email.lower()].append((line_no, email))

            age_raw = (row.get("age") or "").strip()
            if age_raw:
                try:
                    age = int(age_raw)
                    if not (0 < age < 120):
                        issues.append(f"Мөр {line_no}: age={age} — мужаас гадуур (0 < age < 120)")
                except ValueError:
                    issues.append(f"Мөр {line_no}: age='{age_raw}' — бүхэл тоо биш")

    for _, occurrences in email_rows.items():
        if len(occurrences) > 1:
            lines = ", ".join(str(n) for n, _ in occurrences)
            sample_email = occurrences[0][1]
            issues.append(f"Мөр {lines}: {sample_email} давхардсан")

    print(f"Файл: {path} (нийт өгөгдлийн мөр: {row_count})")
    if row_count != 20:
        print(f"Анхаар: мөрийн тоо {row_count} (хүлээгдэж буй: 20)")
    if not issues:
        print("Асуудал олдсонгүй (ЦЭВЭР).")
    else:
        print(f"Нийт {len(issues)} асуудал олдлоо:")
        for item in issues:
            print(f"  {item}")
    return issues


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Хэрэглээ: python3 check_data.py <csv_file>")
    check_csv(sys.argv[1])
