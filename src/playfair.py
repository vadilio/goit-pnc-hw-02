
"""Табличний шифр Плейфера (5×5):
- Літери 'I' та 'J' злиті (J → I).
- Текст кодується диграмами; для пар однакових букв вставляється 'X'.
"""
import re

ALPH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def only_letters(s: str) -> str:
    """Нормалізує рядок до літер A–Z (верхній регістр)."""
    return re.sub(r'[^A-Za-z]', '', s).upper()

def key_square(key: str):
    """
    Будує квадрат 5×5: з ключа (без повторів), потім із залишку алфавіту.
    'J' замінюється на 'I'. Повертає лінійний список та словник позицій.
    """
    key = only_letters(key).replace('J', 'I')
    seen = set()
    square = []
    for ch in key + ALPH:
        ch = 'I' if ch == 'J' else ch
        if ch not in seen and ch in ALPH:
            seen.add(ch); square.append(ch)
        if len(square) == 25:
            break
    pos = {square[i]: (i // 5, i % 5) for i in range(25)}
    return square, pos

def prepare(text: str):
    """
    Готує диграми:
    - видаляє небуквені символи, робить верхній регістр, J→I;
    - якщо пара однакових букв — вставляє 'X' між ними;
    - останню букву доповнює до пари 'X', якщо потрібно.
    """
    s = only_letters(text).replace('J', 'I')
    digraphs = []
    i = 0
    while i < len(s):
        a = s[i]
        b = s[i+1] if i+1 < len(s) else 'X'
        if a == b:
            digraphs.append(a + 'X')
            i += 1
        else:
            digraphs.append(a + b)
            i += 2
    if len(digraphs[-1]) == 1:
        digraphs[-1] += 'X'
    return digraphs

def encrypt(text: str, key: str) -> str:
    """Шифрує за правилами Плейфера (рядок/стовпець/прямокутник)."""
    square, pos = key_square(key)
    grid = [square[i*5:(i+1)*5] for i in range(5)]
    res = []
    for dg in prepare(text):
        a, b = dg[0], dg[1]
        ra, ca = pos[a]; rb, cb = pos[b]
        if ra == rb:      # одна рядкова лінія → праві сусіди
            res.append(grid[ra][(ca+1)%5] + grid[rb][(cb+1)%5])
        elif ca == cb:    # один стовпець → нижні сусіди
            res.append(grid[(ra+1)%5][ca] + grid[(rb+1)%5][cb])
        else:             # прямокутник → міняємо стовпці
            res.append(grid[ra][cb] + grid[rb][ca])
    return ''.join(res)

def decrypt(text: str, key: str) -> str:
    """Дешифрує за оберненими правилами Плейфера."""
    square, pos = key_square(key)
    grid = [square[i*5:(i+1)*5] for i in range(5)]
    text = only_letters(text).replace('J', 'I')
    res = []
    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]
        ra, ca = pos[a]; rb, cb = pos[b]
        if ra == rb:      # одна рядкова лінія → ліві сусіди
            res.append(grid[ra][(ca-1)%5] + grid[rb][(cb-1)%5])
        elif ca == cb:    # один стовпець → верхні сусіди
            res.append(grid[(ra-1)%5][ca] + grid[(rb-1)%5][cb])
        else:             # прямокутник → міняємо стовпці
            res.append(grid[ra][cb] + grid[rb][ca])
    return ''.join(res)

if __name__ == "__main__":
    import sys
    mode, key = sys.argv[1], sys.argv[2]
    data = sys.stdin.read()
    print(encrypt(data, key) if mode == "enc" else decrypt(data, key))
