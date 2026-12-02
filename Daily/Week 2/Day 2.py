# Error Handling
# bagi_aman(a, b)

def bagi_aman(a, b):
    try:
        a = float(a)
        b = float(b)
        return a / b
    except ValueError:
        return "Input harus angka"
    except ZeroDivisionError:
        return "Tidak bisa dibagi 0"

print(bagi_aman(10, 2))      # 5.0
print(bagi_aman("abc", 2))   # Input harus angka
print(bagi_aman(10, 0))      #Tidak bisa dibago 0

# float("abc") memicu ValueError, a / 0 memicu ZeroDivisionError. Setiap error terdapat except sendiri.
# Urutan except tidak berpengaruh hanya saja karena dua error tersebut tidak saling turunan.
