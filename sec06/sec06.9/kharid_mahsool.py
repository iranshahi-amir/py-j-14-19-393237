





def kharid_mahsool(shop):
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

