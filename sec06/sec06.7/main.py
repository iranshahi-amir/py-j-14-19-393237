





import shoro_azmoon
import namayesh_natije
from data_azmoon import azmoon, soal_azmoon, javab_azmoon
while True:
    menu_azmoon_ranandeghi = input("1.Shoro azmoon 2.Namayesh natije 3.Exit: ")
    match menu_azmoon_ranandeghi:
        case "1":
            shoro_azmoon.shoro_azmoon(azmoon, soal_azmoon, javab_azmoon)
        case "2":
            namayesh_natije.namayesh_natije(azmoon)
        case "3":
            print("Barname be payan resid")
            break
        case _:
            print("eshtebah vared kardid")
