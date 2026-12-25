





import naghsh
import naghsh_bazi
import shab
import rooz
import barande
import etelaate_bazi
def ghavanin():
    naghsh.entekhab_naghsh()
    naghsh_bazi.namayesh_naghsh()
    while etelaate_bazi.edame_bazi == True:
        shab.shab()
        barande.barresi_barande()
        if etelaate_bazi.edame_bazi == True:
            rooz.rooz()