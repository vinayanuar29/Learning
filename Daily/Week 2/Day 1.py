#String Manpulation
#bersihkan input(teks)

def bersihkan_input(teks):
    teks = teks.strip().lower()
    while "  " in teks:                  # DUA spasi
        teks = teks.replace("  ", " ")   # dua spasi diganti SATU spasi
    return teks

print(bersihkan_input("   Jude BELLINGHAM main  bola"))
# jude bellingham main bola
# strip() membuang spasi di kiri dan kanan, lower() bikin huruf kecil semua.
# Method string -> teks.strip().lower()
# Shortcut " ".join(teks.split()) hasilnya akan sama, dikarenakan split() tanpa argumen otomatis buang spasis berlebih
