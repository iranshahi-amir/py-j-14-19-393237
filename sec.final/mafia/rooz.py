





import etelaate_bazi
import chalesh
import raygiri
import estelam_vaziyat
import barande
def rooz():
    print("rooz shod")
    for i in range(etelaate_bazi.tedad_bazikon):
        if etelaate_bazi.bazikonan[i][2] == True:
            if etelaate_bazi.bazikonan[i][3] == True:
                print(etelaate_bazi.bazikonan[i][0] + " silent ast")
                continue
            chalesh.chalesh(i)
            print("nobat sohbat: " + etelaate_bazi.bazikonan[i][0])
            input("baraye payan sohbat enter bezanid: ")
            chalesh.payan_chalesh()
    raygiri.raygiri_defaie()
    barande.barresi_barande()
    if etelaate_bazi.edame_bazi == True:
        estelam_vaziyat.estelam_vaziyat()
    for i in range(etelaate_bazi.tedad_bazikon):
        etelaate_bazi.bazikonan[i][3] = False