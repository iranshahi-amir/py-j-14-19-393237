






from soal_azmoon import soal_azmoon
from javab_azmoon import javab_azmoon
from shoro_azmoon import shoro_azmoon
from namayesh_natije import namayesh_natije
from shoro_dobare import shoro_dobare
azmoon = [0, False]
soal_azmoon_list = []
javab_azmoon_list = []
soal_azmoon(soal_azmoon_list)
javab_azmoon(javab_azmoon_list)
while True:
    menu_azmoon_estekhdam = input("1.shoro azmoon 2.namayesh natije 3.shoro dobare azmoon 4.exit: ")
    while True:
        match menu_azmoon_estekhdam:
            case "1":
                menu_azmoon_shoro = input("1.shoro azmoon 2.bargasht be menu asli: ")
                match menu_azmoon_shoro:
                    case "1":
                        shoro_azmoon(azmoon, soal_azmoon_list, javab_azmoon_list)
                        break
                    case "2":
                        break
                    case _:
                        print("eshtebah vared kardid")
                        break
                break
            case "2":
                namayesh_natije(azmoon)
                break
            case "3":
                shoro_dobare(azmoon)
                break
            case "4":
                print("Barname be payan resid")
                break
            case _:
                print("eshtebah vared kardid")
                break
    if menu_azmoon_estekhdam == "4":
        break
