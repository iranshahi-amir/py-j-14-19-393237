






from entekhab_tabaghe import entekhab_tabaghe
from namayesh_tabaghe import namayesh_tabaghe
from bargasht_sefr import bargasht_sefr
asansor = [0, 0]
while True:
    menu_asansor = input("1.Entekhab tabaghe 2.Namayesh tabaghe 3.bargasht be sefr 4.Exit: ")
    while True:
        match menu_asansor:
            case "1":
                entekhab_tabaghe(asansor)
                break
            case "2":
                namayesh_tabaghe(asansor)
                break
            case "3":
                bargasht_sefr(asansor)
                break
            case "4":
                print("Barname be payan resid")
                break
            case _:
                print("eshtebah vared kadid")
                break
    if menu_asansor == "4":
        break
