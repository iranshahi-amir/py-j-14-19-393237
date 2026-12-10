





hesab = [5000000, 0]
while True:
    menu_ATM = input("1.mojody 2.variz 3.bardasht 4.enteghal vajhe 5.exit: ")
    while True:
        match menu_ATM:
            case "1":
                print("mojody hesab shoma: ",hesab[0],"T")
                break
            case "2":
                mablagh_varizi = int(input("mablagh varizi ra vared konid: "))
                hesab[0] += mablagh_varizi
                print("variz ba movafaghiat anjam shod")
                break
            case "3":
                mablagh_bardasht = int(input("mablagh bardasht ra vared konid: "))
                if mablagh_bardasht <= hesab[0]:
                    hesab[0] -= mablagh_bardasht
                    print("bardasht ba movafaghiat anjam shod")
                else:
                    print("mojody hesab kafi nist")
                break
            case "4":
                shomare_hesab = int(input("shomare hesab maghsad ra vared konid: "))
                mablagh_enteghal_vajhe = int(input("mablagh enteghal vajhe ra vared konid: "))
                if mablagh_enteghal_vajhe <= hesab[0]:
                    hesab[0] -= mablagh_enteghal_vajhe
                    hesab[1] += mablagh_enteghal_vajhe
                    print("enteghal vajhe ba movafaghiat be shomare hesab",shomare_hesab,"anjam shod")
                else:
                    print("mojody hesab kafi nist")
                break
            case "5":
                print("lotfan kart khod ra bardarid")
                break
    if menu_ATM == "5":
        break