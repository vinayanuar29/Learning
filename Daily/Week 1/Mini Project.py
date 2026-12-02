#Mini Project "Test Result Summary"
#Input list hasil test, output ringkasan pass/fail/persentase

def ringkasan_test(hasil_test):
    total = len(hasil_test)
    pass_count = hasil_test.count("PASS")
    fail_count = hasil_test.count("FAIL")
    persen_pass = (pass_count / total) * 100

    print("=== TEST RESULT SUMMARY ===")
    print(f"Total test case : {total}")
    print(f"PASS            : {pass_count}")
    print(f"FAIL            : {fail_count}")
    print(f"Pass Rate       : {persen_pass:.1f}%")

hasil = ["PASS", "FAIL", "PASS", "PASS", "FAIL", "PASS"]
ringkasan_test(hasil)