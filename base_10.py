# tebak angka menggunakann 
# 1. while True
# 2. condirional
# 3. break dan continue

while True:
    print("tebak angka!")
    print("--rule--")
    print("kelebihan! ketika angka terlalu sedikit dari target")
    print("kelebihan! ketika angka terlalu bbanyak dari target")
    print("--rule--")
    print("1. main")
    print("2. keluar")

    import random 
    cois = int(input("= "))
    if cois == 1:
        tebak = random.randint(1, 10)
        print("lest play")
        while True:
            masuk = int(input("tebak angkanya = "))
            if masuk == tebak:
                print("y bner, udh gt doang")
                print("angkanya salah = ", tebak)
                break
            elif masuk < tebak:
                print("tambahin lagi")
            else:
                print("kurangin lagi")
                
    elif cois == 2:
        print("bye 👋")
        break
    else:
        print("salah input!")