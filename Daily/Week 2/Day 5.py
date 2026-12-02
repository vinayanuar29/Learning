#Gabungan
#Class TestReport yang menyimpan banyak TestCase

class TestCase:
    def __init__(self, nama, status):
        self.nama = nama
        self.status = status

    def tampilkan(self):
        print(f"{self.nama}: {self.status}")

class TestReport:

    def __init__(self):
        self.daftar = []

    def tambah(self, test_case):
        self.daftar.append(test_case)

    def pass_rate(self):
        if not self.daftar:
            return 0
        lulus = 0
        for tc in self.daftar:
            if tc.status == "PASS":
                lulus += 1
        return lulus / len(self.daftar) * 100 

laporan = TestReport()
laporan.tambah(TestCase("Login", "PASS"))
laporan.tambah(TestCase("Logout", "PASS"))
laporan.tambah(TestCase("Register", "FAIL"))

print(f"Pass rate: {laporan.pass_rate():.1f}%")  #66.7%

#Object akan menyimpan object lain -> self.daftar yang berisi list of TestCase
#if not self.daftar untuk cek list kosong jadi aman dari ZeroDivisionError
#Code membutuhkan class TestCase dan taruh di file yang sama