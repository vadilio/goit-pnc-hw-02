
"""Головний сценарій із обробкою виключень: запис усіх результатів із перевіркою."""
from vigenere import encrypt as vigenere_encrypt, decrypt as vigenere_decrypt
from breakers import break_vigenere
from transposition import encrypt as trans_encrypt, decrypt as trans_decrypt
from double_transposition import encrypt as double_encrypt, decrypt as double_decrypt
from playfair import encrypt as playfair_encrypt, decrypt as playfair_decrypt
import re
import os
import json

PLAINTEXT = "The artist is the creator of beautiful things. To reveal art and conceal the artist is art's aim. The critic is he who can translate into another manner or a new material his impression of beautiful things. The highest, as the lowest, form of criticism is a mode of autobiography. Those who find ugly meanings in beautiful things are corrupt without being charming. This is a fault. Those who find beautiful meanings in beautiful things are the cultivated. For these there is hope. They are the elect to whom beautiful things mean only Beauty. There is no such thing as a moral or an immoral book. Books are well written, or badly written. That is all. The nineteenth-century dislike of realism is the rage of Caliban seeing his own face in a glass. The nineteenth-century dislike of Romanticism is the rage of Caliban not seeing his own face in a glass. The moral life of man forms part of the subject matter of the artist, but the morality of art consists in the perfect use of an imperfect medium. No artist desires to prove anything. Even things that are true can be proved. No artist has ethical sympathies. An ethical sympathy in an artist is an unpardonable mannerism of style. No artist is ever morbid. The artist can express everything. Thought and language are to the artist instruments of an art. Vice and virtue are to the artist materials for an art. From the point of view of form, the type of all the arts is the art of the musician. From the point of view of feeling, the actor's craft is the type. All art is at once surface and symbol. Those who go beneath the surface do so at their peril. Those who read the symbol do so at their peril. It is the spectator, and not life, that art really mirrors. Diversity of opinion about a work of art shows that the work is new, complex, vital. When critics disagree the artist is in accord with himself. We can forgive a man for making a useful thing as long as he does not admire it. The only excuse for making a useless thing is that one admires it intensely. All art is quite useless."

KEY_VIG = "CRYPTOGRAPHY"
KEY_SINGLE = "SECRET"
KEY_DOUBLE_1 = "SECRET"
KEY_DOUBLE_2 = "CRYPTO"
KEY_PLAYFAIR_1 = "MATRIX"
KEY_PLAYFAIR_2 = "CRYPTO"


def only_letters(s: str) -> str:
    """Нормалізує довільний текст до літер A–Z (без пробілів/знаків)."""
    return re.sub(r'[^A-Za-z]', '', s).upper()


def safe_write(path: str, data: str):
    """Безпечний запис файлу з повідомленням про успіх/помилку."""
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(data)
        print(f"Збережено файл: {path}")
    except Exception as e:
        print(f"Помилка запису {path}: {e}")


def main():
    """Послідовно виконує всі пункти ДЗ та зберігає результати у файли."""
    base_dir = os.path.dirname(__file__)
    out_dir = os.path.join(base_dir, "..", "outputs")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except Exception as e:
        print(f"Не вдалося створити теку outputs: {e}")
        return

    clean_pt = only_letters(PLAINTEXT)

    # --- Віженер L1 ---
    try:
        vig_ct = vigenere_encrypt(PLAINTEXT, KEY_VIG)
        safe_write(os.path.join(out_dir, "vigenere_ciphertext.txt"), vig_ct)
        safe_write(os.path.join(out_dir, "vigenere_decrypted.txt"),
                   vigenere_decrypt(vig_ct, KEY_VIG))
    except Exception as e:
        print(f"Помилка у Віженер L1: {e}")

    # --- Віженер L2 (злам) ---
    try:
        klen, kguess = break_vigenere(vig_ct)
        safe_write(os.path.join(out_dir, "vigenere_broken_key_guess.txt"),
                   f"Estimated key length: {klen}\nEstimated key: {kguess}\n")
        safe_write(os.path.join(out_dir, "vigenere_broken_decrypt.txt"),
                   vigenere_decrypt(vig_ct, kguess))
    except Exception as e:
        print(f"Помилка у Віженер L2 (злам): {e}")

    # --- Проста колонкова перестановка L1 ---
    try:
        trans_ct = trans_encrypt(PLAINTEXT, KEY_SINGLE)
        safe_write(os.path.join(
            out_dir, "transposition_single_ct.txt"), trans_ct)
        safe_write(os.path.join(out_dir, "transposition_single_dt.txt"),
                   trans_decrypt(trans_ct, KEY_SINGLE))
    except Exception as e:
        print(f"Помилка у перестановці L1: {e}")

    # --- Подвійна перестановка L2 ---
    try:
        double_ct = double_encrypt(PLAINTEXT, KEY_DOUBLE_1, KEY_DOUBLE_2)
        safe_write(os.path.join(
            out_dir, "double_transposition_ct.txt"), double_ct)
        safe_write(os.path.join(out_dir, "double_transposition_dt.txt"),
                   double_decrypt(double_ct, KEY_DOUBLE_1, KEY_DOUBLE_2))
    except Exception as e:
        print(f"Помилка у подвійній перестановці L2: {e}")

    # --- Табличний шифр (Плейфер) L1 ---
    try:
        play_ct = playfair_encrypt(PLAINTEXT, KEY_PLAYFAIR_1)
        safe_write(os.path.join(out_dir, "playfair_ct.txt"), play_ct)
        safe_write(os.path.join(out_dir, "playfair_dt.txt"),
                   playfair_decrypt(play_ct, KEY_PLAYFAIR_1))
    except Exception as e:
        print(f"Помилка у Плейфер L1: {e}")

    # --- Комбінування: Віженер → Плейфер (CRYPTO) ---
    try:
        combo_ct = playfair_encrypt(vig_ct, KEY_PLAYFAIR_2)
        safe_write(os.path.join(
            out_dir, "combo_vigenere_then_playfair_ct.txt"), combo_ct)
        combo_dt = vigenere_decrypt(playfair_decrypt(
            combo_ct, KEY_PLAYFAIR_2), KEY_VIG)
        safe_write(os.path.join(
            out_dir, "combo_vigenere_then_playfair_dt.txt"), combo_dt)
    except Exception as e:
        print(f"Помилка у комбінованому шифруванні: {e}")

    # --- Запис очищеного тексту ---
    safe_write(os.path.join(out_dir, "plaintext_clean.txt"), clean_pt)


if __name__ == "__main__":
    main()
