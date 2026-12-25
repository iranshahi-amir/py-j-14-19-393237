





import etelaate_bazi
tedad_bazikon_zende = 0
tedad_mafia_zende = 0
def barresi_bazikonan():
    global tedad_bazikon_zende
    global tedad_mafia_zende
    tedad_bazikon_zende = 0
    tedad_mafia_zende = 0
    for i in range(etelaate_bazi.tedad_bazikon):
        if etelaate_bazi.bazikonan[i][2] == True:
            tedad_bazikon_zende += 1
            if etelaate_bazi.bazikonan[i][1] == "godfather" or etelaate_bazi.bazikonan[i][1] == "silencer" or etelaate_bazi.bazikonan[i][1] == "mafia sade":
                tedad_mafia_zende += 1
def hazf_bazikon(shomare_bazikon):
    etelaate_bazi.bazikonan[shomare_bazikon][2] = False


