




masraf_kol = 0
hazine = 0
tedad_mah = 0
while True:
    menu_masraf_bargh = input("1.masraf bargh 2.mohasebe hazine 3.namayesh masraf 4.exit: ")
    match menu_masraf_bargh:
        case "1":
            tedad_mah = int(input("tedad mah ra vared konid: "))

            for i in range(1, tedad_mah +1):
                masraf = int(input("masraf mah ra vared konid: "))
                masraf_kol += masraf
            print("masraf bargh ba movofaghiat sabt shod")
            continue
        case "2":
            if masraf_kol < 0:
                print("masraf bargh ra eshtebah vared kardid")
            elif 0 <= masraf_kol < 100:
                hazine = 500000
            elif 100 <= masraf_kol <= 300:
                hazine = 1000000
            else:
                hazine = 1500000
            print("hazine kol: ",hazine,"T")
            continue
        case "3":
            print("masraf bargh: ",masraf_kol)
            if masraf_kol < 0:
                print("masraf bargh ra eshtebah vared kardid")
            elif 0 <= masraf_kol < 100:
                print("mastaf bargh kam ast")
            elif 100 <= masraf_kol <= 300:
                print("masraf bargh monaseb ast")
            else:
                print("masraf bargh ziad ast")
                continue
        case "4":
            break

