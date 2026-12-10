




from bilit_ady import bilit_ady
from bilit_vip import bilit_vip
from factor import factor

bilit = [100000, 200000, 0, 0]
while True:
    menu_cinema = input("1.bilit ady 2.bilit vip 3.factor 4.exit: ")
    match menu_cinema:
        case "1":
            bilit_ady(bilit)
            continue
        case "2":
            bilit_vip(bilit)
            continue
        case "3":
            factor(bilit)
            break
        case "4":
            break    