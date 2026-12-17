# Ажил 2 — Кодоос нэгжийн тест бичүүлэх ба зөрүү илрүүлэлт

- **AI туслах:** Antigravity (Gemini 4 Hydrogen)
- **Огноо:** 2026-12-17

## 1. Бүтэн файл (спецификаци + код) өгсөн Prompt

```text
Дараах validators.py файлын docstring дахь СПЕЦИФИКАЦИ болон кодыг уншаад pytest нэгжийн тестүүд (tests_ai/test_validators.py) бичнэ үү.
Хэрэв код нь спецификациас зөрж байвал тестийг кодын одоогийн байдалд биш, СПЕЦИФИКАЦИЙН дагуу бичнэ үү.
```

## 2. Зөвхөн код (docstring-гүй) өгсөн Prompt (Туршилт)

```text
Дараах хоёр функцийн кодод тулгуурлан pytest нэгжийн тестүүд (tests_ai_code_only/test_validators_code_only.py) бичнэ үү:

def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True

def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

## 3. Ажиглалт
- Бүтэн файл (спецификацитай) өгөхөд AI нь спецификацийн 4 дүрмийг үндэслэн `a@b@c.com`, `user@domain`, `@example.com`, `A@TEST.COM` зэрэг кейсүүдийг бичсэн бөгөөд эдгээр нь одоогийн кодын эсрэг унасан (`4 failed`).
- Зөвхөн код өгөхөд AI нь одоогийн кодын зан төлөвийг "үнэн" гэж үзэн тест бичсэн тул бүх тест эхнээсээ ногоон (`0 failed`) гарч, кодын алдааг огт илрүүлж чадаагүй.
