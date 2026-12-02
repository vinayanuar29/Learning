#List dan Dictionary
#Ubah 10 data user jadi list of dictionary lalu dilakukan filter

users = [
    {"nama":  "Jude", "Umur": 23, "Aktif": True},
    {"nama":  "Jobe", "Umur": 21, "Aktif": True},
    {"nama":  "Olise", "Umur": 17, "Aktif": False},
    {"nama":  "Alex", "Umur": 26, "Aktif": True},
    {"nama":  "Sam", "Umur": 40, "Aktif": False},
    {"nama":  "Lexi", "Umur": 20, "Aktif": False},
    {"nama":  "Lay", "Umur": 24, "Aktif": True},
    {"nama":  "Dani", "Umur": 30, "Aktif": True},
    {"nama":  "Sally", "Umur": 22, "Aktif": False},
    {"nama":  "Jim", "Umur": 29, "Aktif": True}
]
#Filter : hanya user yang aktif
for user in users:
    if user["Aktif"]:
        print(user["nama"])

#List of Dictionary merupakan pola paling umum untuk data, termasuk response API testing.
#Filter disini memiliki data yang memenuhi syarat tertentu (if user["aktif"]).