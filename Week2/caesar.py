"""
Praktikum 2A - Caesar Cipher: Enkripsi dan Dekripsi

"""

import string

ALFABET = string.ascii_uppercase


def caesar_encrypt(text, shift):
    """C = (P + k) mod 26. Huruf besar/kecil dipertahankan, non-huruf tidak diubah."""
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch
    return result


def caesar_decrypt(text, shift):
    """P = (C - k) mod 26, cukup memakai enkripsi dengan shift negatif."""
    return caesar_encrypt(text, -shift)


def tabel_substitusi(shift):
    """Menampilkan pemetaan A-Z ke huruf hasil pergeseran."""
    return f"Plain : {ALFABET}\nCipher: {caesar_encrypt(ALFABET, shift)}"


def uji(plaintext, shift):
    ciphertext = caesar_encrypt(plaintext, shift)
    decrypted = caesar_decrypt(ciphertext, shift)
    status = "OK" if decrypted == plaintext else "GAGAL"
    print(
        f"shift={shift} | {plaintext:<19} -> {ciphertext:<19} -> {decrypted:<19} [{status}]"
    )
    return decrypted == plaintext


if __name__ == "__main__":
    # 1. Enkripsi dan dekripsi dasar
    plaintext = "HELLO MAHASISWA"
    shift = 3
    ciphertext = caesar_encrypt(plaintext, shift)
    decrypted = caesar_decrypt(ciphertext, shift)

    print("=== 1. Enkripsi dan dekripsi ===")
    print("Plaintext :", plaintext)
    print("Shift     :", shift)
    print("Ciphertext:", ciphertext)
    print("Decrypted :", decrypted)

    # 2. Menguji beberapa shift dan plaintext
    print("\n=== 2. Uji beberapa shift dan plaintext ===")
    daftar_plaintext = ["HELLO MAHASISWA", "KRIPTOGRAFI", "Keamanan Informasi!"]
    semua_ok = all(uji(p, s) for s in (3, 5, 7) for p in daftar_plaintext)
    print("Semua dekripsi kembali ke plaintext:", semua_ok)

    # 3. Tabel substitusi: satu huruf selalu dipetakan ke satu huruf yang sama
    print("\n=== 3. Tabel substitusi shift 3 ===")
    print(tabel_substitusi(3))

    # 4. Ruang kunci: shift 0 dan 26 menghasilkan teks yang sama dengan plaintext
    print("\n=== 4. Ruang kunci Caesar ===")
    for s in (0, 26, 29):
        print(f"shift={s:2d} -> {caesar_encrypt(plaintext, s)}")
    print("Shift 29 sama dengan shift 3 (29 mod 26 = 3).")
    print("Kunci yang bermakna hanya 25 kemungkinan (shift 1-25).")
