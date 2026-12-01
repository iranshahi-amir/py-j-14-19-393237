





masraf_bargh = [0, 0, 0]
while True:
    menu_masraf_bargh = input("1.masraf bargh 2.mohasebe hazine 3.namayesh masraf 4.exit: ")
    match menu_masraf_bargh:
        case "1":
            masraf_bargh[2] = int(input("tedad mah ra vared konid: "))

            for i in range(1, masraf_bargh[2] +1):
                masraf = int(input("masraf mah ra vared konid: "))
                masraf_bargh[0] += masraf
            print("masraf bargh ba movofaghiat sabt shod")
            continue
        case "2":
            if masraf_bargh[0] < 0:
                print("masraf bargh ra eshtebah vared kardid")
            elif 0 <= masraf_bargh[0] < 100:
                masraf_bargh[1] = 500000
            elif 100 <= masraf_bargh[0] <= 300:
                masraf_bargh[1] = 1000000
            else:
                masraf_bargh[1] = 1500000
            print("hazine kol: ",masraf_bargh[1],"T")
            continue
        case "3":
            print("masraf bargh: ",masraf_bargh[0])
            if masraf_bargh[0] < 0:
                print("masraf bargh ra eshtebah vared kardid")
            elif 0 <= masraf_bargh[0] < 100:
                print("mastaf bargh kam ast")
            elif 100 <= masraf_bargh[0] <= 300:
                print("masraf bargh monaseb ast")
            else:
                print("masraf bargh ziad ast")
                continue
        case "4":
            break