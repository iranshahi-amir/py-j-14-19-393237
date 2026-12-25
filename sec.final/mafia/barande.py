





import etelaate_bazi
import bazikonan
def barresi_barande():
    bazikonan.barresi_bazikonan()
    if bazikonan.tedad_mafia_zende == 0:
        print("shahrvandan barande shodand")
        etelaate_bazi.edame_bazi = False
    elif bazikonan.tedad_mafia_zende >= bazikonan.tedad_bazikon_zende - bazikonan.tedad_mafia_zende:
        print("mafia barande shod")
        etelaate_bazi.edame_bazi = False
