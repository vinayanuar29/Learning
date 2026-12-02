#OOP Dasar
#Class TestCase

class TestCase:
    def __init__(self, nama, status):
        self.nama = nama
        self.status = status

    def tampilkan(self):
        print(f"{self.nama}: {self.status}")

tc1 = TestCase("Login", "PASS")
tc2 = TestCase("Register", "FAIL")
tc1.tampilkan() #Login: PASS
tc2.tampilkan() #Register: FAIL

#TestCase itu cetakan, tc1 dan tc2 itu object hasil output.
#__init__ jalan otomatis pas object dibuat dan self.nama menyimpan data ke object.
# Pola dasar Page Object Model yang akan dipakai di Playwright

