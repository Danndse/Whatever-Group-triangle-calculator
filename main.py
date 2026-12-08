"""Kalkulator interaktif berbasis terminal untuk segitiga siku-siku.

Modul ini menyediakan fungsi perhitungan sisi (alas, tinggi, sisi miring),
luas, dan keliling segitiga siku-siku beserta validasi input dan alur CLI.

Cara menjalankan program:
    python main.py
"""

import math

def hitung_sisi_miring(alas: float, tinggi: float) -> float:
    """Menghitung panjang sisi miring (c) menggunakan rumus Pythagoras.

    Args:
        alas: Panjang sisi alas segitiga (a), harus bernilai positif.
        tinggi: Panjang sisi tinggi segitiga (b), harus bernilai positif.

    Returns:
        Panjang sisi miring segitiga (c).

    Examples:
        >>> round(hitung_sisi_miring(3.0, 4.0), 2)
        5.0
        >>> round(hitung_sisi_miring(6.0, 8.0), 2)
        10.0
    """
    return math.sqrt(alas**2 + tinggi**2)

def hitung_sisi_tegak(sisi_miring: float, sisi_diketahui: float) -> float:
    """Menghitung sisi tegak jika sisi miring dan satu sisi lain diketahui.

    Args:
        sisi_miring: Panjang sisi miring segitiga (c).
        sisi_diketahui: Panjang satu sisi tegak yang sudah diketahui (a atau b).

    Returns:
        Panjang sisi tegak yang dicari.

    Raises:
        ValueError: Jika sisi miring tidak lebih panjang dari sisi yang diketahui.

    Examples:
        >>> round(hitung_sisi_tegak(5.0, 3.0), 2)
        4.0
        >>> round(hitung_sisi_tegak(13.0, 5.0), 2)
        12.0
    """
    # Sisi miring pada segitiga siku-siku selalu terpanjang; nilai lebih kecil/sama tidak valid secara geometri.
    if sisi_miring <= sisi_diketahui:
        raise ValueError("Sisi miring harus lebih panjang dari sisi lainnya.")
    return math.sqrt(sisi_miring**2 - sisi_diketahui**2)

def hitung_luas(alas: float, tinggi: float) -> float:
    """Menghitung luas segitiga siku-siku menggunakan alas dan tinggi.

    Args:
        alas: Panjang sisi alas segitiga (a).
        tinggi: Panjang sisi tinggi segitiga (b).

    Returns:
        Luas segitiga siku-siku.

    Examples:
        >>> hitung_luas(6.0, 4.0)
        12.0
        >>> hitung_luas(3.0, 4.0)
        6.0
    """
    # Luas segitiga sama dengan setengah kali alas dikali tinggi.
    return 0.5 * alas * tinggi

def hitung_keliling(alas: float, tinggi: float, sisi_miring: float) -> float:
    """Menghitung keliling segitiga siku-siku dari panjang ketiga sisinya.

    Args:
        alas: Panjang sisi alas segitiga (a).
        tinggi: Panjang sisi tinggi segitiga (b).
        sisi_miring: Panjang sisi miring segitiga (c).

    Returns:
        Keliling segitiga siku-siku.

    Examples:
        >>> hitung_keliling(3.0, 4.0, 5.0)
        12.0
        >>> hitung_keliling(6.0, 8.0, 10.0)
        24.0
    """
    return alas + tinggi + sisi_miring

def lengkapi_sisi(
    a: float, b: float, c: float, wajib_dicari: bool = True
) -> tuple[float, float, float, str]:
    """Memvalidasi input dan melengkapi nilai a, b, dan c sesuai operasi.

    Args:
        a: Panjang sisi alas, atau -1 jika belum diketahui.
        b: Panjang sisi tinggi, atau -1 jika belum diketahui.
        c: Panjang sisi miring, atau -1 jika belum diketahui.
        wajib_dicari: Jika True, tepat satu sisi harus bernilai -1.

    Returns:
        Tuple berisi (a, b, c, info) dengan nilai sisi yang sudah dilengkapi
        dan pesan informasi singkat.

    Raises:
        ValueError: Jika ada sisi selain -1 yang <= 0, jumlah -1 tidak sesuai
            aturan operasi, atau sisi miring tidak lebih panjang dari sisi tegak.
    """
    sisi_daftar = [a, b, c]
    # Nilai -1 dipakai sebagai penanda sisi yang belum diketahui saat input CLI.
    jumlah_dicari = sisi_daftar.count(-1)

    for nilai in sisi_daftar:
        if nilai != -1 and nilai <= 0:
            raise ValueError("Panjang sisi yang diketahui harus lebih besar dari 0.")

    if wajib_dicari:
        if jumlah_dicari != 1:
            raise ValueError("Masukkan tepat satu nilai -1 untuk sisi yang dicari.")
    else:
        if jumlah_dicari > 1:
            raise ValueError(
                "Masukkan maksimal satu nilai -1 jika ada sisi yang belum diketahui."
            )

    if jumlah_dicari == 0:
        if c <= a or c <= b:
            raise ValueError(
                "Sisi miring (c) harus lebih panjang dari alas (a) dan tinggi (b)."
            )
        return a, b, c, "Semua sisi sudah diketahui."

    if a == -1:
        a = hitung_sisi_tegak(c, b)
        info = f"Panjang sisi alas (a): {a:.5f}"
    elif b == -1:
        b = hitung_sisi_tegak(c, a)
        info = f"Panjang sisi tinggi (b): {b:.5f}"
    else:
        c = hitung_sisi_miring(a, b)
        info = f"Panjang sisi miring (c): {c:.5f}"

    return a, b, c, info

def proses_operasi(pilihan: str, a: float, b: float, c: float) -> str:
    """Menjalankan operasi kalkulator berdasarkan pilihan menu yang dipilih.

    Args:
        pilihan: Nomor operasi ("1" untuk sisi, "2" untuk luas, "3" untuk keliling).
        a: Nilai sisi alas atau -1.
        b: Nilai sisi tinggi atau -1.
        c: Nilai sisi miring atau -1.

    Returns:
        Pesan string hasil perhitungan yang siap ditampilkan.

    Raises:
        ValueError: Jika pilihan operasi tidak dikenal atau input sisi tidak valid.
    """
    # Mode "1" (hitung sisi) mewajibkan satu sisi ditandai -1; mode lain boleh lengkap.
    wajib_dicari = pilihan == "1"
    a_lengkap, b_lengkap, c_lengkap, info_sisi = lengkapi_sisi(
        a, b, c, wajib_dicari=wajib_dicari
    )

    if pilihan == "1":
        return info_sisi
    if pilihan == "2":
        luas = hitung_luas(a_lengkap, b_lengkap)
        return f"Luas segitiga: {luas:.5f}"
    if pilihan == "3":
        keliling = hitung_keliling(a_lengkap, b_lengkap, c_lengkap)
        return f"Keliling segitiga: {keliling:.5f}"

    raise ValueError("Pilihan operasi tidak dikenal.")

def tampilkan_menu_operasi() -> None:
    """Menampilkan daftar pilihan operasi kalkulator segitiga siku-siku.

    Returns:
        None.
    """
    print("\nPilih operasi yang diinginkan:")
    print("1. Hitung sisi (Pythagoras)")
    print("2. Hitung luas")
    print("3. Hitung keliling")

def minta_pilihan_operasi() -> str:
    """Meminta dan memvalidasi pilihan nomor operasi (1-3) dari pengguna.

    Returns:
        String pilihan valid ("1", "2", atau "3").
    """
    while True:
        pilihan = input("Masukkan nomor operasi (1-3): ").strip()
        if pilihan in {"1", "2", "3"}:
            return pilihan
        print("Error: Pilih angka 1, 2, atau 3.")

def tampilkan_petunjuk_input(pilihan: str) -> None:
    """Menampilkan format dan contoh input yang sesuai dengan operasi terpilih.

    Args:
        pilihan: Nomor operasi aktif ("1", "2", atau "3").

    Returns:
        None.
    """
    if pilihan == "1":
        print(
            "\nFormat input: <alas> <tinggi> <sisi_miring> (isi -1 pada sisi yang"
            " dicari)"
        )
        print("Contoh: 3 4 -1  atau  -1 4 5")
    else:
        print(
            "\nFormat input: <alas> <tinggi> <sisi_miring> (isi semua sisi jika"
            " lengkap, atau -1 pada sisi yang belum diketahui)"
        )
        print("Contoh: 3 4 5  atau  3 4 -1")

def jalankan_program() -> None:
    """Menjalankan alur utama kalkulator segitiga siku-siku secara interaktif.

    Returns:
        None.
    """
    print("=== Kalkulator Segitiga Siku-Siku ===")
    tampilkan_menu_operasi()
    pilihan_berikutnya = minta_pilihan_operasi()

    while True:
        pilihan = pilihan_berikutnya
        tampilkan_petunjuk_input(pilihan)

        mentah = input("Masukkan nilai a b c: ").strip().split()
        if len(mentah) != 3:
            print("Error: Masukkan tepat 3 angka yang dipisahkan spasi.")
            continue

        try:
            a, b, c = map(float, mentah)
            hasil = proses_operasi(pilihan, a, b, c)
        except ValueError as err:
            print(f"Error: {err}")
            continue

        print("\nHasil:")
        print(hasil)

        while True:
            print(
                "\nLanjut? Ketik 1 (Sisi), 2 (Luas), 3 (Keliling) untuk pilih operasi,"
                " atau 'n'/'exit' untuk selesai:"
            )
            respon = input("Pilihan Anda: ").strip().lower()

            if respon in {"1", "2", "3"}:
                pilihan_berikutnya = respon
                break
            if respon in {"n", "no", "exit", "quit", "0"}:
                print("Terima kasih! Program selesai.")
                return

            print(
                "Error: Masukkan 1, 2, atau 3 untuk lanjut, atau 'n'/'exit' untuk"
                " mengakhiri program."
            )

if __name__ == "__main__":
    jalankan_program()