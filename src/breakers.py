
"""Інструменти зламу шифру Віженера:
- Метод Касіскі: пошук повторів та НСД відстаней → припущення довжини ключа.
- Тест Фрідмана: оцінка довжини ключа за індексом співпадіння (IC).
- Відновлення ключа для фіксованої довжини (χ²-порівняння частот по колонках).
"""
import re
from collections import Counter, defaultdict

# Базовий алфавіт та мапи індексів
ALPH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"  # Базовий алфавіт
A2I = {c: i for i, c in enumerate(ALPH)}
I2A = {i: c for i, c in enumerate(ALPH)}

# Відсоткові частоти англійських літер для χ²-оцінки
EN_FREQ = {
    'A': 8.167, 'B': 1.492, 'C': 2.782, 'D': 4.253, 'E': 12.702, 'F': 2.228,
    'G': 2.015, 'H': 6.094, 'I': 6.966, 'J': 0.153, 'K': 0.772, 'L': 4.025,
    'M': 2.406, 'N': 6.749, 'O': 7.507, 'P': 1.929, 'Q': 0.095, 'R': 5.987,
    'S': 6.327, 'T': 9.056, 'U': 2.758, 'V': 0.978, 'W': 2.360, 'X': 0.150,
    'Y': 1.974, 'Z': 0.074
}

def only_letters(s: str) -> str:
    """Нормалізує текст: лишає A–Z, видаляє пробіли/знаки, робить верхній регістр."""
    return re.sub(r'[^A-Za-z]', '', s).upper()

def kasiski(ct: str, min_len: int = 3, max_len: int = 5):
    """
    Метод Касіскі: шукає повторювані підрядки довжиною [min_len..max_len].
    Повертає НСД усіх відстаней між повтореннями та список відстаней.
    """
    ct = only_letters(ct)
    repeats = defaultdict(list)
    for n in range(min_len, max_len + 1):
        for i in range(len(ct) - n + 1):
            seq = ct[i:i + n]
            repeats[seq].append(i)

    from math import gcd
    g = 0
    distances = []
    for seq, pos in repeats.items():
        if len(pos) >= 3:  # щонайменше 3 входження
            for i in range(len(pos) - 1):
                d = pos[i + 1] - pos[i]
                distances.append(d)
                g = gcd(g, d)
    return g, distances

def friedman(ct: str):
    """
    Тест Фрідмана: оцінює індекс співпадіння (IC) та довжину ключа.
    Повертає (k_est, IC).
    """
    ct = only_letters(ct)
    N = len(ct)
    counts = Counter(ct)
    IC = (sum(c * (c - 1) for c in counts.values()) / (N * (N - 1))) if N > 1 else 0.0
    K0, Kr = 0.067, 1/26  # для англійської
    if IC - Kr == 0:
        return 1, IC
    k_est = (K0 - Kr) / (IC - Kr) * (N * (IC - Kr) / ((N - 1) * K0 - (N - 1) * Kr))
    return max(1, round(k_est)), IC

def break_by_keylen(ct: str, keylen: int) -> str:
    """
    Відновлення ключа заданої довжини:
    - Розбиває шифртекст на колонки за модулем keylen.
    - Для кожної колонки підбирає зсув (0..25) з мінімальною χ²-відстанню до англійської.
    """
    ct = only_letters(ct)
    key = []
    for i in range(keylen):
        column = ct[i::keylen]
        best_shift, best_score = None, 1e9
        N = len(column) or 1
        from collections import Counter
        counts = None
        for s in range(26):
            # Декодуємо "Цезарем" цю колонку з зсувом s
            dec = [(A2I[ch] - s) % 26 for ch in column]
            counts = Counter(dec)
            # χ²: порівняння частот
            score = 0.0
            for j in range(26):
                observed = counts.get(j, 0) * 100 / N
                expected = EN_FREQ[chr(65 + j)]
                score += (observed - expected) ** 2 / expected
            if score < best_score:
                best_score, best_shift = score, s
        key.append(chr(65 + best_shift))
    return ''.join(key)

def break_vigenere(ct: str, try_max_key: int = 20):
    """
    Комплексний злам:
    - Кандидати довжин: Касіскі, Фрідман, а також 2..try_max_key.
    - Для кожного кандидата відновлюємо ключ break_by_keylen() і
      обираємо найкращий варіант за простою метрикою (IC+χ²).
    """
    kas_gcd, _ = kasiski(ct)
    fried_k, _ = friedman(ct)
    candidates = set([kas_gcd, fried_k] + list(range(2, min(try_max_key + 1, 26))))
    scored = []

    def dec_with_key(ct, key):
        res = []
        ct = only_letters(ct)
        L = len(key)
        for i, ch in enumerate(ct):
            k = ord(key[i % L]) - 65
            res.append(chr((ord(ch) - 65 - k) % 26 + 65))
        return ''.join(res)

    from collections import Counter
    for k in sorted(c for c in candidates if 2 <= c <= try_max_key):
        key_guess = break_by_keylen(ct, k)
        pt_guess = dec_with_key(ct, key_guess)
        N = len(pt_guess) or 1
        counts = Counter(pt_guess)
        # Індекс співпадіння розшифрованого
        ICp = (sum(c * (c - 1) for c in counts.values()) / (N * (N - 1))) if N > 1 else 0.0
        # χ² для англ. тексту
        chi = 0.0
        for j in range(26):
            observed = counts.get(chr(65 + j), 0) * 100 / N
            expected = EN_FREQ[chr(65 + j)]
            chi += (observed - expected) ** 2 / expected
        score = abs(ICp - 0.0667) + chi / 100  # комбінація метрик
        scored.append((score, k, key_guess))

    scored.sort()
    return scored[0][1], scored[0][2]

if __name__ == "__main__":
    # Приклади:
    #   python3 breakers.py kasiski < ct.txt
    #   python3 breakers.py friedman < ct.txt
    #   python3 breakers.py break < ct.txt
    import sys, json
    mode = sys.argv[1]
    data = sys.stdin.read()
    if mode == "kasiski":
        g, d = kasiski(data)
        print(json.dumps({"gcd": g, "distances": d[:100]}))
    elif mode == "friedman":
        k, ic = friedman(data)
        print(json.dumps({"k_est": k, "IC": ic}))
    else:
        k, key = break_vigenere(data)
        print(json.dumps({"keylen": k, "key": key}))
