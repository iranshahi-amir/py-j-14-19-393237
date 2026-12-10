





shop = [500000, 0, 0, 0, 0, 0]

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

                        if shop[0] >= gheymat_kol and tedad > 0:
                            shop[0] -= gheymat_kol
                            shop[1] += gheymat_kol
                            shop[2] += tedad
                            print("Kharid anjam shod")
                        else:
                            print("Pool kafi nist ya tedad eshtebah ast")

                    case "mouse":
                        gheymat_kol = 50000 * tedad

                        if shop[0] >= gheymat_kol and tedad > 0:
                            shop[0] -= gheymat_kol
                            shop[1] += gheymat_kol
                            shop[3] += tedad
                            print("Kharid anjam shod")
                        else:
                            print("Pool kafi nist ya tedad eshtebah ast")

                    case "keyboard":
                        gheymat_kol = 100000 * tedad

                        if shop[0] >= gheymat_kol and tedad > 0:
                            shop[0] -= gheymat_kol
                            shop[1] += gheymat_kol
                            shop[4] += tedad
                            print("Kharid anjam shod")
                        else:
                            print("Pool kafi nist ya tedad eshtebah ast")

                    case "monitor":
                        gheymat_kol = 200000 * tedad

                        if shop[0] >= gheymat_kol and tedad > 0:
                            shop[0] -= gheymat_kol
                            shop[1] += gheymat_kol
                            shop[5] += tedad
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
                            if shop[2] > 0:
                                print("Tedad laptop:", shop[2])
                        case 2:
                            if shop[3] > 0:
                                print("Tedad mouse:", shop[3])
                        case 3:
                            if shop[4] > 0:
                                print("Tedad keyboard:", shop[4])
                        case 4:
                            if shop[5] > 0:
                                print("Tedad monitor:", shop[5])

                break

            case "4":
                print("Pool baghimande:", shop[0], "T")
                print("Majmoo kharid:", shop[1], "T")
                break

            case "5":
                
                print("Barname be payan resid")
                break

            case _:
                print("Entekhab eshtebah ast")
                break

    if menu_shop == "5":
        break