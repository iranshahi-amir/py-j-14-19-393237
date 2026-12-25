





from os import system
import etelaate_bazi
def namayesh_naghsh():
    for i in range(etelaate_bazi.tedad_bazikon):
        system("cls")
        print("nobat bazikon: " + etelaate_bazi.bazikonan[i][0])
        input("baraye didan naghsh enter bezanid: ")
        system("cls")
        print("naghsh shoma: " + etelaate_bazi.bazikonan[i][1])
        input("baraye edame enter bezanid: ")
        system("cls")
