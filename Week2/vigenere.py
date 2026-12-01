"""
Praktikum 2C - Vigenère Cipher

"""


def _siapkan_kunci(key):
    key = key.upper()
    if not key or not key.isalpha():
        raise ValueError("Key harus berupa huruf A-Z dan tidak boleh kosong.")
    return key


def vigenere(text, key, mode="encrypt"):
    """C = (P + K) mod 26 untuk enkripsi, P = (C - K) mod 26 untuk dekripsi."""
    key = _siapkan_kunci(key)
    arah = 1 if mode == "encrypt" else -1
    result = ""
    key_index = 0
    for ch in text:
        if ch.isalpha():
            shift = ord(key[key_index % len(key)]) - ord("A")
            base = ord("A") if ch.isupper() else ord("a")
            result += chr((ord(ch) - base + arah * shift) % 26 + base)
            key_index += 1
        else:
            result += ch
    return result


def vigenere_encrypt(plaintext, key):
    return vigenere(plaintext, key, "encrypt")


def vigenere_decrypt(ciphertext, key):
    return vigenere(ciphertext, key, "decrypt")


def caesar_encrypt(text, shift):
    return "".join(
        chr((ord(c) - 65 + shift) % 26 + 65) if c.isalpha() else c for c in text.upper()
    )


def tabel_per_huruf(plaintext, key):
    """Menampilkan proses enkripsi huruf demi huruf."""
    key = _siapkan_kunci(key)
    print("Pos | P | Key | Shift | C")
    idx = 0
    for ch in plaintext.upper():
        if not ch.isalpha():
            continue
        k = key[idx % len(key)]
        shift = ord(k) - ord("A")
        c = chr((ord(ch) - 65 + shift) % 26 + 65)
        print(f"{idx + 1:3d} | {ch} |  {k}  |  {shift:2d}   | {c}")
        idx += 1


def demo(plaintext, key):
    ciphertext = vigenere_encrypt(plaintext, key)
    decrypted = vigenere_decrypt(ciphertext, key)
    print("Plaintext :", plaintext)
    print("Key       :", key)
    print("Ciphertext:", ciphertext)
    print("Decrypted :", decrypted)
    return ciphertext


if __name__ == "__main__":
    # 1. Enkripsi dengan key KEY
    print("=== 1. Enkripsi dengan key KEY ===")
    demo("RAHASIA", "KEY")
    print()
    tabel_per_huruf("RAHASIA", "KEY")

    # 2. Mengganti key menjadi AMAN
    print("\n=== 2. Key diganti menjadi AMAN ===")
    demo("RAHASIA", "AMAN")
    print()
    tabel_per_huruf("RAHASIA", "AMAN")
    print(
        "Catatan: huruf kunci A berarti shift 0, sehingga huruf plaintext"
        " di posisi itu tidak berubah."
    )

    # 3. Plaintext dengan huruf berulang: Caesar vs Vigenère
    print("\n=== 3. Huruf berulang: Caesar vs Vigenere ===")
    p = "SALAM SAPA KAKAK"
    print("Plaintext          :", p)
    print("Caesar  (shift 3)  :", caesar_encrypt(p, 3))
    print("Vigenere (key KEY) :", vigenere_encrypt(p, "KEY"))
    print(
        "Pada Caesar setiap A selalu menjadi D; pada Vigenere A bisa menjadi K, E, atau Y."
    )

    # 4. Masalah key yang diulang-ulang
    print("\n=== 4. Masalah key yang diulang ===")
    p = "AAAAAAAAAAAA"
    print("Plaintext :", p)
    print("Key       : KEY")
    print("Ciphertext:", vigenere_encrypt(p, "KEY"))
    p = "DATA RAHASIA KAMI DATA RAHASIA KAMI"
    c = vigenere_encrypt(p, "KEY")
    print("\nPlaintext :", p)
    print("Ciphertext:", c)
    huruf_c = "".join(ch for ch in c if ch.isalpha())
    pola = huruf_c[:3]
    posisi = [i for i in range(len(huruf_c) - 2) if huruf_c[i : i + 3] == pola]
    jarak = posisi[1] - posisi[0]
    print(f"Pola '{pola}' muncul di indeks {posisi}, jarak = {jarak} huruf.")
    print(
        f"{jarak} adalah kelipatan panjang key (3), sehingga ciphertext ikut berulang."
    )
    print(
        "Pola berulang seperti inilah yang dimanfaatkan metode Kasiski"
        " untuk menebak panjang key."
    )

    # 5. Validasi key
    print("\n=== 5. Validasi key ===")
    try:
        vigenere_encrypt("RAHASIA", "K3Y")
    except ValueError as e:
        print("Error:", e)
