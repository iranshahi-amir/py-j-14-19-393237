





import etelaate_bazi
import bazikonan
def estelam_vaziyat():
    if etelaate_bazi.tedad_estelam_vaziyat < 2:
        bazikonan.barresi_bazikonan()
        tedad_ray_mosbat = 0
        for i in range(etelaate_bazi.tedad_bazikon):
            if etelaate_bazi.bazikonan[i][2] == True:
                print("nobat raygiri: " + etelaate_bazi.bazikonan[i][0])
                while True:
                    ray = input("1.are\n2.na\nray shoma: ")
                    if ray == "1":
                        tedad_ray_mosbat += 1
                        break
                    elif ray == "2":
                        break
                    else:
                        print("vorodi eshtebah ast")
        if tedad_ray_mosbat * 2 >= bazikonan.tedad_bazikon_zende:
            tedad_mafia_hazf_shode = 0
            for i in range(etelaate_bazi.tedad_bazikon):
                if etelaate_bazi.bazikonan[i][2] == False:
                    if etelaate_bazi.bazikonan[i][1] == "godfather" or etelaate_bazi.bazikonan[i][1] == "silencer" or etelaate_bazi.bazikonan[i][1] == "mafia sade":
                        tedad_mafia_hazf_shode += 1
            print("tedad mafia haye hazf shode: " + str(tedad_mafia_hazf_shode))
            etelaate_bazi.tedad_estelam_vaziyat += 1
        else:
            print("ray kafi nist")
    else:
        print("emkan estelam vaziyat tamam shode ast")