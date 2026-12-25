





import random
import etelaate_bazi
def entekhab_naghsh():
    for i in range(etelaate_bazi.tedad_bazikon):
        while True:
            esm = input("esm bazikon ra vared konid: ")
            if esm == "" or esm.isspace() == True:
                print("esm khali ast")
            else:
                esm_tekrar = False
                for k in range(len(etelaate_bazi.bazikonan)):
                    if etelaate_bazi.bazikonan[k][0] == esm:
                        esm_tekrar = True
                if esm_tekrar == False:
                    etelaate_bazi.bazikonan.append([esm, "", True, False])
                    break
                else:
                    print("in esm ghablan sabt shode ast")
    random.shuffle(etelaate_bazi.naghsh_ha)
    for i in range(etelaate_bazi.tedad_bazikon):
        etelaate_bazi.bazikonan[i][1] = etelaate_bazi.naghsh_ha[i]
    print("\n" + "naghsh bazikonan entekhab shod")