huj = input("hujjat topshirilganmi: ")
suhbt = input("Suhbatdan otildimi: ")
test = input("testdan otildimi: ")

if huj == "ha":
    if suhbt == "ha":
        if test == "ha":
            print("siz ishga qabul qilindingiz")
        else:
            print("Avvalo testdan oting")
    else:
        print("avvalo suhbatdan oting")
else:
    print("avvalo hujjat topshiring")
