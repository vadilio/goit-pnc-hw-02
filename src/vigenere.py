
"""Шифр Віженера: модуль для симетричного шифрування/дешифрування.
- Працює лише з літерами A–Z (усе інше відкидається), регістр → верхній.
- Ключ циклічно повторюється по довжині тексту.
"""
import re

# Алфавіт та зручні перетворення символів ↔ індекс
ALPH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"  # Алфавіт для індексування
A2I = {c: i for i, c in enumerate(ALPH)}  # літера → індекс [0..25]
I2A = {i: c for i, c in enumerate(ALPH)}  # індекс → літера

def only_letters(s: str) -> str:
    """Залишає тільки літери A–Z та переводить до верхнього регістру."""
    return re.sub(r'[^A-Za-z]', '', s).upper()

def encrypt(plaintext: str, key: str) -> str:
    """Шифрує plaintext за Віженером з використанням key."""
    pt = only_letters(plaintext)
    key = only_letters(key)
    res = []
    for i, ch in enumerate(pt):
        k = A2I[key[i % len(key)]]       # циклічний індекс ключа
        res.append(I2A[(A2I[ch] + k) % 26])  # (p+k) mod 26
    return ''.join(res)

def decrypt(ciphertext: str, key: str) -> str:
    """Дешифрує ciphertext за Віженером з використанням key."""
    ct = only_letters(ciphertext)
    key = only_letters(key)
    res = []
    for i, ch in enumerate(ct):
        k = A2I[key[i % len(key)]]
        res.append(I2A[(A2I[ch] - k) % 26])  # (c-k) mod 26
    return ''.join(res)

if __name__ == "__main__":
    # Використання з CLI:
    #   python3 vigenere.py enc KEY < input.txt
    #   python3 vigenere.py dec KEY < input.txt
    import sys
    mode, key = sys.argv[1], sys.argv[2]
    data = sys.stdin.read()
    print(encrypt(data, key) if mode == "enc" else decrypt(data, key))
