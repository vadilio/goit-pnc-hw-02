
"""Подвійна колонкова перестановка:
- Послідовне застосування простої перестановки: encrypt(pt, k1) → encrypt(..., k2).
- Для дешифрування: decrypt(ct, k2) → decrypt(..., k1).
"""
import sys
import transposition as t

def encrypt(plaintext: str, k1: str, k2: str) -> str:
    """Шифрує подвійною перестановкою (k1 потім k2)."""
    return t.encrypt(t.encrypt(plaintext, k1), k2)

def decrypt(ciphertext: str, k1: str, k2: str) -> str:
    """Дешифрує зворотнім порядком (спочатку k2, потім k1)."""
    return t.decrypt(t.decrypt(ciphertext, k2), k1)

if __name__ == "__main__":
    mode, k1, k2 = sys.argv[1], sys.argv[2], sys.argv[3]
    data = sys.stdin.read()
    print(encrypt(data, k1, k2) if mode == "enc" else decrypt(data, k1, k2))
