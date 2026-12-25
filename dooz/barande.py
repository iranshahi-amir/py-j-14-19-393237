





import safhe_bazi
barande = False
def baresi_barande():
    global barande
    if safhe_bazi.dooz[0] == safhe_bazi.dooz[1] == safhe_bazi.dooz[2]:
        barande = True
    elif safhe_bazi.dooz[3] == safhe_bazi.dooz[4] == safhe_bazi.dooz[5]:
        barande = True
    elif safhe_bazi.dooz[6] == safhe_bazi.dooz[7] == safhe_bazi.dooz[8]:
        barande = True
    elif safhe_bazi.dooz[0] == safhe_bazi.dooz[3] == safhe_bazi.dooz[6]:
        barande = True
    elif safhe_bazi.dooz[1] == safhe_bazi.dooz[4] == safhe_bazi.dooz[7]:
        barande = True
    elif safhe_bazi.dooz[2] == safhe_bazi.dooz[5] == safhe_bazi.dooz[8]:
        barande = True
    elif safhe_bazi.dooz[0] == safhe_bazi.dooz[4] == safhe_bazi.dooz[8]:
        barande = True
    elif safhe_bazi.dooz[2] == safhe_bazi.dooz[4] == safhe_bazi.dooz[6]:
        barande = True
    else:
        barande = False
