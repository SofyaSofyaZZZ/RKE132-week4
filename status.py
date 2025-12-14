email = input("Sisesta e-post: ")
pin = input("Sisesta PIN-kood: ")

if email != "test@test.ee" or pin != "0000":
    print("Ligipääs keelatud!")
else:
    print("Tere tulemast!")
