





pool = 500000
kharid_kol = 0

tedad_laptop = 0
tedad_mouse = 0
tedad_keyboard = 0
tedad_monitor = 0

while True:
    menu_shop = input("1.namayesh mahsoolat 2.kharid mahsool 3.namayesh sabad kharid 4.namayesh mojoodi pool 5.Exit: ")

    while True:
        match menu_shop:

            case "1":
                for i in range(1, 5):
                    match i:
                        case 1:
                            print("Laptop = 300000T")
                        case 2:
                            print("Mouse = 50000T")
                        case 3:
                            print("Keyboard = 100000T")
                        case 4:
                            print("Monitor = 200000T")
                break

            case "2":
                esm_mahsool = input("esm mahsool ra vared konid: ")
                tedad = int(input("tedad ra vared konid: "))

                match esm_mahsool:

                    case "laptop":
                        gheymat_kol = 300000 * tedad

                        if pool >= gheymat_kol and tedad > 0:
                            pool -= gheymat_kol
                            kharid_kol += gheymat_kol
                            tedad_laptop += tedad
                            print("Kharid anjam shod")
                        else:
                            print("Pool kafi nist ya tedad eshtebah ast")

                    case "mouse":
                        gheymat_kol = 50000 * tedad

                        if pool >= gheymat_kol and tedad > 0:
                            pool -= gheymat_kol
                            kharid_kol += gheymat_kol
                            tedad_mouse += tedad
                            print("Kharid anjam shod")
                        else:
                            print("Pool kafi nist ya tedad eshtebah ast")

                    case "keyboard":
                        gheymat_kol = 100000 * tedad

                        if pool >= gheymat_kol and tedad > 0:
                            pool -= gheymat_kol
                            kharid_kol += gheymat_kol
                            tedad_keyboard += tedad
                            print("Kharid anjam shod")
                        else:
                            print("Pool kafi nist ya tedad eshtebah ast")

                    case "monitor":
                        gheymat_kol = 200000 * tedad

                        if pool >= gheymat_kol and tedad > 0:
                            pool -= gheymat_kol
                            kharid_kol += gheymat_kol
                            tedad_monitor += tedad
                            print("Kharid anjam shod")
                        else:
                            print("Pool kafi nist ya tedad eshtebah ast")

                    case _:
                        print("Mahsool vojood nadarad")

                break

            case "3":
                print("Sabad kharid:")

                for i in range(1, 5):
                    match i:
                        case 1:
                            if tedad_laptop > 0:
                                print("Tedad laptop:", tedad_laptop)
                        case 2:
                            if tedad_mouse > 0:
                                print("Tedad mouse:", tedad_mouse)
                        case 3:
                            if tedad_keyboard > 0:
                                print("Tedad keyboard:", tedad_keyboard)
                        case 4:
                            if tedad_monitor > 0:
                                print("Tedad monitor:", tedad_monitor)

                break

            case "4":
                print("Pool baghimande:",pool,"T")
                break

            case "5":
                print("Majmoo kharid:",kharid_kol,"T")
                print("Barname be payan resid")
                break

            case _:
                print("Entekhab eshtebah ast")
                break

    if menu_shop == "5":
        break