





from joghrafia import joghrafia
from tarikh import tarikh
from emtiaz import emtiaz
from rotbe import rotbe
mosabeghe = [0, 0, 0, False, False]
while True:
    menu_mosabeghe = input("1.mosabeghe joghrafia 2.mosabeghe tarikh 3.moshahede emtiaz 4.namayesh rotbe 5.exit: ")
    while True:
        match menu_mosabeghe:
            case "1":
                menu_mosabeghe_joghrafia = input("1.aghaz mosabeghe 2.barghasht be menu asly: ")
                match menu_mosabeghe_joghrafia:
                    case "1":
                        joghrafia(mosabeghe)
                        break
                    case "2":
                        break
                break
            case "2":
                menu_mosabeghe_tarikh = input("1.aghaz mosabeghe 2.barghasht be menu asly: ")
                match menu_mosabeghe_tarikh:
                    case "1":
                        tarikh(mosabeghe)
                        break
                    case "2":
                        break
                break
            case "3":
                emtiaz(mosabeghe)
                break
            case "4":
                rotbe(mosabeghe)
                break
            case "5":
                print("bername baste shod")
                break
            case _:
                print("entekhab namotabar ast")
                break
    if menu_mosabeghe == "5":
        break