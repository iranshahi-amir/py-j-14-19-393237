





import kharid_mahsool
import namayesh_mahsoolat
import namayesh_mojoodi
import namayesh_sabad_kharid
shop = [500000, 0, 0, 0, 0, 0]
while True:
    menu_shop = input("1.namayesh mahsoolat 2.kharid mahsool 3.namayesh sabad kharid 4.namayesh mojoodi pool 5.Exit: ")
    while True:
        match menu_shop:
            case "1":
                namayesh_mahsoolat.namayesh_mahsoolat()
                break
            case "2":
                kharid_mahsool.kharid_mahsool(shop)
                break
            case "3":
                namayesh_sabad_kharid.namayesh_sabad_kharid(shop)
                break
            case "4":
                namayesh_mojoodi.namayesh_mojoodi(shop)
                break
            case "5":           
                print("Barname be payan resid")
                break
            case _:
                print("Entekhab eshtebah ast")
                break
    if menu_shop == "5":
        break