"""
Praktikum 2B - Brute Force Caesar

"""

import time


def caesar_decrypt(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result += chr((ord(ch) - base - shift) % 26 + base)
        else:
            result += ch
    return result


# Kamus kecil kata umum (Indonesia + Inggris) untuk menilai "kebermaknaan" teks
KAMUS = {
    "HELLO",
    "MAHASISWA",
    "KRIPTOGRAFI",
    "KEAMANAN",
    "INFORMASI",
    "DATA",
    "RAHASIA",
    "PESAN",
    "INI",
    "ADALAH",
    "DAN",
    "YANG",
    "DI",
    "KE",
    "DARI",
    "THE",
    "AND",
    "IS",
    "SECRET",
    "MESSAGE",
    "KAMPUS",
    "BELAJAR",
    "SANDI",
}


def skor(teks):
    """Jumlah kata dalam teks yang terdapat di kamus."""
    return sum(1 for kata in teks.upper().split() if kata.strip(".,!?") in KAMUS)


def brute_force(ciphertext, tampilkan_semua=True):
    mulai = time.perf_counter()
    kandidat = []
    for shift in range(26):
        hasil = caesar_decrypt(ciphertext, shift)
        kandidat.append((skor(hasil), shift, hasil))
    durasi_ms = (time.perf_counter() - mulai) * 1000

    terbaik = max(kandidat)  # skor tertinggi
    if tampilkan_semua:
        for s, shift, hasil in kandidat:
            penanda = "  <-- kandidat terbaik" if shift == terbaik[1] else ""
            print(f"shift={shift:2d} -> {hasil}{penanda}")
    return terbaik, durasi_ms


if __name__ == "__main__":
    # 1. Ciphertext pertama
    ciphertext = "KHOOR PDKDVLVZD"
    print("=== 1. Semua kemungkinan dekripsi Caesar ===")
    print("Ciphertext:", ciphertext)
    (s, shift, hasil), durasi = brute_force(ciphertext)
    print(f"\nKunci ditemukan: shift={shift} -> {hasil} (skor kamus={s})")
    print(f"Waktu mencoba 26 kunci: {durasi:.3f} ms")

    # 2. Ciphertext lain dengan shift yang tidak diberitahukan ke program
    ciphertext2 = "Rypwavnyhmp hkhsho zhukp rhtwbz"
    print("\n=== 2. Uji ciphertext lain (kunci tidak diketahui) ===")
    print("Ciphertext:", ciphertext2)
    (s, shift, hasil), durasi = brute_force(ciphertext2, tampilkan_semua=False)
    print(f"Kunci ditemukan: shift={shift} -> {hasil} (skor kamus={s})")
    print(f"Waktu mencoba 26 kunci: {durasi:.3f} ms")
