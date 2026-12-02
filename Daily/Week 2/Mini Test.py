# Mini test ringkasan_test

def ringkasan_test(hasil_test):
    try: 
        persen_pass = (hasil_test.count("PASS") / len(hasil_test)) * 100
        print(f"Pass rate: {persen_pass:.if}%")
    except ZeroDivisionError:
        print("Belum ada test case")

ringkasan_test([]) #Belum ada test case