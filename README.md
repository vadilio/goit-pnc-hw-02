
# goit-pnc-hw-02

Домашня робота: класичні шифри — Віженер, перестановка, табличний (Плейфер), Kasiski/Friedman.

## Структура
- `src/`
  - `vigenere.py` — шифр Віженера (enc/dec)
  - `breakers.py` — Kasiski та тест Фрідмана + автоматичний підбір ключа
  - `transposition.py` — проста колонкова перестановка (enc/dec)
  - `double_transposition.py` — подвійна перестановка (enc/dec)
  - `playfair.py` — табличний шифр Плейфера (enc/dec)
  - `main.py` — запускає всі рівні із текстом із завдання
- `outputs/` — згенеровані шифртексти/розшифрування
- `README.md`, `REPORT.md`

## Швидкий старт
```bash
cd src
python3 main.py
```

Або окремо, приклад для Віженера:
```bash
python3 vigenere.py enc CRYPTOGRAPHY < ../outputs/plaintext_clean.txt > /tmp/ct.txt
python3 vigenere.py dec CRYPTOGRAPHY < /tmp/ct.txt
```

## Ключі за замовчуванням
- Віженер: `CRYPTOGRAPHY`
- Проста перестановка: `SECRET`
- Подвійна перестановка: `SECRET` + `CRYPTO`
- Плейфер (табличний): ключ-фраза `MATRIX`
- Комбіновано: Віженер → Плейфер (`CRYPTO`)
