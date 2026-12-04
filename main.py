
import math

def hitung_sisi_miring(alas: float, tinggi: float) -> float:
  """Menghitung panjang sisi miring (c) menggunakan rumus Pythagoras."""
  return math.sqrt(alas**2 + tinggi**2)

def hitung_sisi_tegak(sisi_miring: float, sisi_diketahui: float) -> float:
  """Menghitung sisi tegak (a atau b) jika sisi miring dan satu sisi lain diketahui."""
  if sisi_miring <= sisi_diketahui:
    raise ValueError("Sisi miring harus lebih panjang dari sisi lainnya.")
  return math.sqrt(sisi_miring**2 - sisi_diketahui**2)

def proses_segitiga_siku(a: float, b: float, c: float) -> str:
  """Memvalidasi input dan menghitung sisi yang bernilai -1."""
  sisi_daftar = [a, b, c]
  jumlah_dicari = sisi_daftar.count(-1)

  if jumlah_dicari != 1:
    return "Masukkan tepat satu nilai -1 untuk sisi yang ingin dicari."

  # Cek sisi yang bukan -1 harus bernilai positif
  for nilai in sisi_daftar:
    if nilai != -1 and nilai <= 0:
      return "Panjang sisi yang diketahui harus lebih besar dari 0."

  if a == -1:
    hasil = hitung_sisi_tegak(c, b)
    return f"Panjang sisi alas (a): {hasil:.5f}"

  if b == -1:
    hasil = hitung_sisi_tegak(c, a)
    return f"Panjang sisi tinggi (b): {hasil:.5f}"

  hasil = hitung_sisi_miring(a, b)
  return f"Panjang sisi miring (c): {hasil:.5f}"


def jalankan_program() -> None:
  print("=== Kalkulator Segitiga Siku-Siku (Pythagoras) ===")
  print(
      "Format input: <alas> <tinggi> <sisi_miring> (isi -1 pada sisi yang"
      " dicari)"
  )
  print("Contoh: 3 4 -1  atau  -1 4 5\n")

  while True:
    mentah = input("Masukkan nilai a b c: ").strip().split()

    if len(mentah) != 3:
      print("Error: Masukkan tepat 3 angka yang dipisahkan spasi.\n")
      continue

    try:
      a, b, c = map(float, mentah)
    except ValueError:
      print("Error: Semua input harus berupa angka yang valid.\n")
      continue

    print(proses_segitiga_siku(a, b, c))

    lanjut = (
        input("\nHitung segitiga lain? (y/n): ").strip().lower()
    )  #[cite: 2]
    if lanjut in ["n", "no", "exit", "quit"]:
      print("Terima kasih! Program selesai.")
      break
    print()

if __name__ == "__main__":
  jalankan_program()

import math

def hitung_sisi_miring(alas: float, tinggi: float) -> float:
  """Menghitung panjang sisi miring (c) menggunakan rumus Pythagoras."""
  return math.sqrt(alas**2 + tinggi**2)

def hitung_sisi_tegak(sisi_miring: float, sisi_diketahui: float) -> float:
  """Menghitung sisi tegak (a atau b) jika sisi miring dan satu sisi lain diketahui."""
  if sisi_miring <= sisi_diketahui:
    raise ValueError("Sisi miring harus lebih panjang dari sisi lainnya.")
  return math.sqrt(sisi_miring**2 - sisi_diketahui**2)

def hitung_luas(alas: float, tinggi: float) -> float:
  """Menghitung luas segitiga siku-siku menggunakan alas dan tinggi."""
  return 0.5 * alas * tinggi

def hitung_keliling(alas: float, tinggi: float, sisi_miring: float) -> float:
  """Menghitung keliling segitiga siku-siku dari panjang ketiga sisinya."""
  return alas + tinggi + sisi_miring

def lengkapi_sisi(
    a: float, b: float, c: float, wajib_dicari: bool = True
) -> tuple[float, float, float, str]:
  """Memvalidasi input dan melengkapi nilai a, b, dan c sesuai kebutuhan operasi."""
  sisi_daftar = [a, b, c]
  jumlah_dicari = sisi_daftar.count(-1)

  for nilai in sisi_daftar:
    if nilai != -1 and nilai <= 0:
      raise ValueError("Panjang sisi yang diketahui harus lebih besar dari 0.")

  if wajib_dicari:
    if jumlah_dicari != 1:
      raise ValueError("Masukkan tepat satu nilai -1 untuk sisi yang dicari.")
  else:
    if jumlah_dicari > 1:
      raise ValueError("Masukkan maksimal satu nilai -1 jika ada sisi yang belum diketahui.")

  if jumlah_dicari == 0:
    if c <= a or c <= b:
      raise ValueError("Sisi miring (c) harus lebih panjang dari alas (a) dan tinggi (b).")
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
  """Memvalidasi input dan menjalankan operasi sesuai pilihan (1: sisi, 2: luas, 3: keliling)."""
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
  """Menampilkan daftar pilihan operasi kalkulator segitiga siku-siku."""
  print("\nPilih operasi yang diinginkan:")
  print("1. Hitung sisi (Pythagoras)")
  print("2. Hitung luas")
  print("3. Hitung keliling")

def minta_pilihan_operasi() -> str:
  """Meminta dan memvalidasi pilihan nomor operasi (1-3) dari pengguna."""
  while True:
    pilihan = input("Masukkan nomor operasi (1-3): ").strip()
    if pilihan in {"1", "2", "3"}:
      return pilihan
    print("Error: Pilih angka 1, 2, atau 3.")

def tampilkan_petunjuk_input(pilihan: str) -> None:
  """Menampilkan format dan contoh input yang sesuai dengan operasi terpilih."""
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
  """Menjalankan alur utama kalkulator segitiga siku-siku secara interaktif."""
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

import math

def hitung_sisi_miring(alas: float, tinggi: float) -> float:
  """Menghitung panjang sisi miring (c) menggunakan rumus Pythagoras."""
  return math.sqrt(alas**2 + tinggi**2)

def hitung_sisi_tegak(sisi_miring: float, sisi_diketahui: float) -> float:
  """Menghitung sisi tegak (a atau b) jika sisi miring dan satu sisi lain diketahui."""
  if sisi_miring <= sisi_diketahui:
    raise ValueError("Sisi miring harus lebih panjang dari sisi lainnya.")
  return math.sqrt(sisi_miring**2 - sisi_diketahui**2)

def hitung_luas(alas: float, tinggi: float) -> float:
  """Menghitung luas segitiga siku-siku menggunakan alas dan tinggi."""
  return 0.5 * alas * tinggi

def hitung_keliling(alas: float, tinggi: float, sisi_miring: float) -> float:
  """Menghitung keliling segitiga siku-siku dari panjang ketiga sisinya."""
  return alas + tinggi + sisi_miring

def lengkapi_sisi(
    a: float, b: float, c: float, wajib_dicari: bool = True
) -> tuple[float, float, float, str]:
  """Memvalidasi input dan melengkapi nilai a, b, dan c sesuai kebutuhan operasi."""
  sisi_daftar = [a, b, c]
  jumlah_dicari = sisi_daftar.count(-1)

  for nilai in sisi_daftar:
    if nilai != -1 and nilai <= 0:
      raise ValueError("Panjang sisi yang diketahui harus lebih besar dari 0.")

  if wajib_dicari:
    if jumlah_dicari != 1:
      raise ValueError("Masukkan tepat satu nilai -1 untuk sisi yang dicari.")
  else:
    if jumlah_dicari > 1:
      raise ValueError("Masukkan maksimal satu nilai -1 jika ada sisi yang belum diketahui.")

  if jumlah_dicari == 0:
    if c <= a or c <= b:
      raise ValueError("Sisi miring (c) harus lebih panjang dari alas (a) dan tinggi (b).")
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
  """Memvalidasi input dan menjalankan operasi sesuai pilihan (1: sisi, 2: luas, 3: keliling)."""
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
  """Menampilkan daftar pilihan operasi kalkulator segitiga siku-siku."""
  print("\nPilih operasi yang diinginkan:")
  print("1. Hitung sisi (Pythagoras)")
  print("2. Hitung luas")
  print("3. Hitung keliling")

def minta_pilihan_operasi() -> str:
  """Meminta dan memvalidasi pilihan nomor operasi (1-3) dari pengguna."""
  while True:
    pilihan = input("Masukkan nomor operasi (1-3): ").strip()
    if pilihan in {"1", "2", "3"}:
      return pilihan
    print("Error: Pilih angka 1, 2, atau 3.")

def tampilkan_petunjuk_input(pilihan: str) -> None:
  """Menampilkan format dan contoh input yang sesuai dengan operasi terpilih."""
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
  """Menjalankan alur utama kalkulator segitiga siku-siku secara interaktif."""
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