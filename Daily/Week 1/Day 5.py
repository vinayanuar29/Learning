#Gabungan
#Hitung berapa test case pass dan fail dari sebuah list

hasil_test = ["PASS", "FAIL", "PASS", "PASS", "FAIL", "PASS"]
pass_count = 0
fail_count = 0

for hasil in hasil_test:
    if hasil == "PASS":
        pass_count += 1
    else:
        fail_count += 1
print(f"PASS: {pass_count}")
print(f"FAIL: {fail_count}")

#Gabungan list + loop + if/else + variable counter.
#pass_count += 1 menambahkan 1 ketika "PASS".
#Untuk shortcut hasil_test.count("PASS").