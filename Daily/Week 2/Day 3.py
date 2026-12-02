#File Handling
#tulis hasil test ke file, membaca lagi dan menghitung PASS / FAILED

hasil = ["PASS", "FAIL", "PASS", "PASS", "FAIL"]

with open("hasil_test.txt", "w") as f:
    for h in hasil:
        f.write(h + "\n")

pass_count = 0
fail_count = 0

with open("hasil_test.txt", "r") as f:
    for baris in f:
        status = baris.strip()
        if status == "PASS":
            pass_count += 1
        elif status == "FAIL":
            fail_count += 1

print(f"PASS: {pass_count}, FAIL: {fail_count}")

# "w" menmimpa isian lama dengan "r" baca
# for baris in f baca dari file perbaris
# strip() merupakan barissan yang dibaca bawa \n di ujunggnya tanpa itu "PASS\n" == "PASS" hasilnya false.
