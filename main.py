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