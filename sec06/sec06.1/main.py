





from bardasht import bardasht
from enteghal import enteghal
from mojody import mojody
from variz import variz
hesab = [5000000, 0]
while True:
    menu_ATM = input("1.mojody 2.variz 3.bardasht 4.enteghal vajhe 5.exit: ")
    while True:
        match menu_ATM:
            case "1":
                mojody(hesab)
                break
            case "2":
                variz(hesab)
                break
            case "3":
                bardasht(hesab)
                break
            case "4":
                enteghal(hesab)
                break
            case "_":
                print("entekhab namotabar ast")
                break
            case "5":
                print("lotfan kart khod ra bardarid")
                break
    if menu_ATM == "5":
        break