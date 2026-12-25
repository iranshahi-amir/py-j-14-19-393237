





import etelaate_bazi
shomare_chalesh = -1
zaman_chalesh = ""
def chalesh(shomare_sohbat):
    global shomare_chalesh
    global zaman_chalesh
    shomare_chalesh = -1
    zaman_chalesh = ""
    tedad_darkhast = 0
    bazikonan_darkhast = []
    for k in range(etelaate_bazi.tedad_bazikon):
        if etelaate_bazi.bazikonan[shomare_sohbat][2] == True and etelaate_bazi.bazikonan[shomare_sohbat][3] == False and etelaate_bazi.bazikonan[k][2] == True and k != shomare_sohbat and etelaate_bazi.bazikonan[k][3] == False:
            while True:
                darkhast = input("aya darkhast chalesh darid?\n1.bale\n2.kheyr: ")
                if darkhast == "1":
                    bazikonan_darkhast.append(k)
                    tedad_darkhast += 1
                    break
                elif darkhast == "2":
                    break
                else:
                    print("vorodi eshtebah ast")
    if tedad_darkhast > 0:
        print("bazikonan darkhast dahande: ")
        for k in range(tedad_darkhast):
            print(str(k + 1) + "." + etelaate_bazi.bazikonan[bazikonan_darkhast[k]][0])
        while True:
            entekhab = input("kodam bazikon chalesh begirad? ")
            if entekhab.isdecimal() == True:
                entekhab = int(entekhab)
                if entekhab > 0 and entekhab <= tedad_darkhast:
                    shomare_chalesh = bazikonan_darkhast[entekhab - 1]
                    break
                else:
                    print("shomare eshtebah ast")
            else:
                print("adad vared konid")
        print("bazikon entekhab shode: " + etelaate_bazi.bazikonan[shomare_chalesh][0])
        while True:
            zaman = input("1. shoro sohbat\n2. payan sohbat\nzaman chalesh ra entekhab konid: ")
            if zaman == "1" or zaman == "2":
                zaman_chalesh = zaman
                break
            else:
                print("vorodi eshtebah ast")
        if zaman_chalesh == "1":
            print("challenge ghabl az sohbat asli")
            print("nobat sohbat: " + etelaate_bazi.bazikonan[shomare_chalesh][0])
            input("baraye payan sohbat enter bezanid: ")
def payan_chalesh():
    global shomare_chalesh
    global zaman_chalesh
    if zaman_chalesh == "2":
        print("challenge bad az sohbat asli")
        print("nobat sohbat: " + etelaate_bazi.bazikonan[shomare_chalesh][0])
        input("baraye payan sohbat enter bezanid: ")
    shomare_chalesh = -1
    zaman_chalesh = ""