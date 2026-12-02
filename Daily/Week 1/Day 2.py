#Loop(For, While)
#Loop daftar test case dan cetak statusnya

test_case = ["Login", "Logout", "Register", "Reset Password"]
hasil = [("Login", "PASS"), ("Logout", "PASS"), ("Register", "FAIL"), ("Reset Password", "PASSED")]

for nama, status in hasil:
    print(f"{nama}: {status}")

#Versi data statusnya, menggunakan list yang diisi pasangan nama dan status.
#For nama, status in hasil otomatis memecah tiap pasangan jadi 2 variabel.
