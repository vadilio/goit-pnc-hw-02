
"""Проста колонкова перестановка (Columnar Transposition):
- Під час шифрування текст заповнює сітку рядками, а зчитується стовпчиками згідно
  рангу символів ключа (лексикографічний порядок + стабільність індексів).
"""
import re, math

ALPH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"  # Використовується для нормалізації
def only_letters(s: str) -> str:
    """Прибирає все, крім A–Z, та робить верхній регістр."""
    return re.sub(r'[^A-Za-z]', '', s).upper()

def key_order(key: str):
    """Обчислює ранги символів ключа для визначення порядку стовпців."""
    key = only_letters(key)
    pairs = sorted([(ch, i) for i, ch in enumerate(key)], key=lambda x: (x[0], x[1]))
    order = [None] * len(key)
    for rank, (_, idx) in enumerate(pairs):
        order[idx] = rank
    return order

def encrypt(plaintext: str, key: str) -> str:
    """Шифрує методом колонкової перестановки за ключем (без явного паддінгу у виході)."""
    pt = only_letters(plaintext)
    k = only_letters(key)
    cols = len(k)
    order = key_order(k)
    rows = math.ceil(len(pt) / cols)

    grid = [['X'] * cols for _ in range(rows)]  # X як технічна заповнювач
    idx = 0
    for r in range(rows):
        for c in range(cols):
            if idx < len(pt):
                grid[r][c] = pt[idx]
                idx += 1

    res = []
    for target_rank in range(cols):
        c = order.index(target_rank)
        for r in range(rows):
            res.append(grid[r][c])
    return ''.join(res)

def decrypt(ciphertext: str, key: str) -> str:
    """Дешифрує колонкову перестановку за ключем (відновлює заповнення по стовпцях)."""
    ct = only_letters(ciphertext)
    k = only_letters(key)
    cols = len(k)
    order = key_order(k)
    rows = math.ceil(len(ct) / cols)

    grid = [[''] * cols for _ in range(rows)]
    total = len(ct)
    base = total // cols
    extra = total % cols

    col_lens = [base + (1 if order.index(r) < extra else 0) for r in range(cols)]

    idx = 0
    for target_rank in range(cols):
        c = order.index(target_rank)
        L = col_lens[c]
        for r in range(L):
            grid[r][c] = ct[idx]
            idx += 1

    res = []
    for r in range(rows):
        for c in range(cols):
            if grid[r][c]:
                res.append(grid[r][c])
    return ''.join(res)

if __name__ == "__main__":
    import sys
    mode, key = sys.argv[1], sys.argv[2]
    data = sys.stdin.read()
    print(encrypt(data, key) if mode == "enc" else decrypt(data, key))
