# Name: Farhan Ahmad Sidiqui
# Roll Number: RU-25-10501
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.2 - Text Forensics & Password Policy Auditor

import re


def mask_email(email):
    local, domain = email.split("@", 1)
    if len(local) <= 2:
        return local[0] + "*" * (len(local) - 1) + "@" + domain
    return local[0] + "*" * (len(local) - 2) + local[-1] + "@" + domain


def mask_phone(phone):
    digits = re.sub(r"\D", "", phone)
    return "*" * (len(digits) - 4) + digits[-4:]


def text_report(paragraph):
    words = re.findall(r"[A-Za-z0-9']+", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    upper = sum(1 for c in paragraph if c.isupper())
    lower = sum(1 for c in paragraph if c.islower())
    digits = sum(1 for c in paragraph if c.isdigit())
    spaces = sum(1 for c in paragraph if c.isspace())
    special = len(paragraph) - upper - lower - digits - spaces

    palindromes = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
    reversed_words = [w[::-1] for w in words]

    masked = paragraph
    for email in re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", paragraph):
        masked = masked.replace(email, mask_email(email))
    for phone in re.findall(r"\b\d{10}\b", paragraph):
        masked = masked.replace(phone, mask_phone(phone))

    print("\n===== TEXT FORENSICS REPORT =====")
    print(f"Word count       : {len(words)}")
    print(f"Sentence count   : {len(sentences)}")
    print("Character breakdown:")
    print(f"  Uppercase : {upper}")
    print(f"  Lowercase : {lower}")
    print(f"  Digits    : {digits}")
    print(f"  Special   : {special}")
    print(f"  Spaces    : {spaces}")
    print(f"Palindrome words : {palindromes if palindromes else 'None'}")
    print(f"Reversed words   : {' '.join(reversed_words)}")
    print(f"Whole text reversed (slicing): {paragraph[::-1]}")
    print(f"Masked preview   : {masked}")


def password_audit(pwd):
    rules = [
        ("Length >= 10", len(pwd) >= 10),
        ("Has uppercase AND lowercase", any(c.isupper() for c in pwd) and any(c.islower() for c in pwd)),
        ("Contains a digit", any(c.isdigit() for c in pwd)),
        ("Contains a symbol", any(not c.isalnum() and not c.isspace() for c in pwd)),
        ("No spaces", " " not in pwd),
    ]
    score = 0
    print("\n===== PASSWORD POLICY AUDIT =====")
    for name, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
        score += ok
    level = "Weak" if score <= 2 else "Moderate" if score <= 4 else "Strong"
    print(f"Strength score: {score}/5 ({level})")


def main():
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter a candidate password: ")
    text_report(paragraph)
    password_audit(password)


if __name__ == "__main__":
    main()
