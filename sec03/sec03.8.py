





mojoodi = 0
kol_tolid = 0
kol_forosh = 0
daramad = 0
hazine = 0

while True:
    menu_karkhone = input("1.Tolid mahsool 2.Foroosh mahsool 3.Barresi mojoodi anbar 4.Mohasebe daramad 5.Mohasebe hazine tolid 6.Gozaresh roozane 7.Exit: ")

    while True:
        match menu_karkhone:

            case "1":
                tedad_tolid = int(input("Tedad tolid ra vared konid: "))

                if tedad_tolid > 0:
                    mojoodi += tedad_tolid
                    kol_tolid += tedad_tolid
                    hazine += tedad_tolid * 50000
                    print("Mahsool tolid shod")
                    print("Mojoodi:", mojoodi)

                else:
                    print("Tedad bayad bishtar az sefr bashad")

                break

            case "2":
                tedad_forosh = int(input("Tedad forosh ra vared konid: "))

                if tedad_forosh > 0:

                    if tedad_forosh <= mojoodi:
                        mojoodi -= tedad_forosh
                        kol_forosh += tedad_forosh
                        daramad += tedad_forosh * 80000
                        print("Forosh anjam shod")
                        print("Mojoodi:", mojoodi)

                    else:
                        print("Mojoodi kafi nist")

                else:
                    print("Tedad bayad bishtar az sefr bashad")

                break

            case "3":
                print("Mojoodi anbar:", mojoodi)
                print("Kol mahsool tolid shode:", kol_tolid)
                print("Kol mahsool forosh rafte:", kol_forosh)
                break

            case "4":
                print("Daramad kol:",daramad,"T")
                break

            case "5":
                print("Hazine tolid kol:",hazine,"T")
                break

            case "6":
                print("Gozaresh 7 rooze factory")

                for rooz in range(1, 8):
                    print("Rooz:", rooz)
                    print("Kol tolid:", kol_tolid)
                    print("Kol forosh:", kol_forosh)
                    print("Daramad:", daramad)
                    print("Hazine:", hazine)
                    print("Mojoodi:", mojoodi)
                    print("Sood ya zarar:", daramad , hazine)

                break

            case "7":
                print("Barname be payan resid")
                break

            case _:
                print("entekhab eshtebah ast")
                break

    if menu_karkhone == "7":
        break