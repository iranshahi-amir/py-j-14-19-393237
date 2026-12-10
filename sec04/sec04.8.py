





karkhone = [0, 0, 0, 0, 0]

while True:
    menu_karkhone = input("1.Tolid mahsool 2.Foroosh mahsool 3.Barresi mojoodi anbar 4.Mohasebe daramad 5.Mohasebe hazine tolid 6.Gozaresh roozane 7.Exit: ")

    while True:
        match menu_karkhone:

            case "1":
                tedad_tolid = int(input("Tedad tolid ra vared konid: "))

                if tedad_tolid > 0:
                    karkhone[0] += tedad_tolid
                    karkhone[1] += tedad_tolid
                    karkhone[4] += tedad_tolid * 50000
                    print("Mahsool tolid shod")
                    print("Mojoodi:", karkhone[0])

                else:
                    print("Tedad bayad bishtar az sefr bashad")

                break

            case "2":
                tedad_forosh = int(input("Tedad forosh ra vared konid: "))

                if tedad_forosh > 0:

                    if tedad_forosh <= karkhone[0]:
                        karkhone[0] -= tedad_forosh
                        karkhone[2] += tedad_forosh
                        karkhone[3] += tedad_forosh * 80000
                        print("Forosh anjam shod")
                        print("Mojoodi:", karkhone[0])

                    else:
                        print("Mojoodi kafi nist")

                else:
                    print("Tedad bayad bishtar az sefr bashad")

                break

            case "3":
                print("Mojoodi anbar:", karkhone[0])
                print("Kol mahsool tolid shode:", karkhone[1])
                print("Kol mahsool forosh rafte:", karkhone[2])
                break

            case "4":
                print("Daramad kol:", karkhone[3], "T")
                break

            case "5":
                print("Hazine tolid kol:", karkhone[4], "T")
                break

            case "6":
                print("Gozaresh 7 rooze factory")

                for rooz in range(1, 8):
                    print("Rooz:", rooz)
                    print("Kol tolid:", karkhone[1])
                    print("Kol forosh:", karkhone[2])
                    print("Daramad:", karkhone[3])
                    print("Hazine:", karkhone[4])
                    print("Mojoodi:", karkhone[0])
                    print("Sood ya zarar:", karkhone[3], karkhone[4])

                break

            case "7":
                print("Barname be payan resid")
                break

            case _:
                print("entekhab eshtebah ast")
                break

    if menu_karkhone == "7":
        break