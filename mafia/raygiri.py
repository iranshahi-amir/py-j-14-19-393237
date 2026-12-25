





import etelaate_bazi
import bazikonan
def raygiri_defaie():
    bazikonan.barresi_bazikonan()
    tedad_ray = []
    for i in range(etelaate_bazi.tedad_bazikon):
        tedad_ray.append(0)
    for i in range(etelaate_bazi.tedad_bazikon):
        if etelaate_bazi.bazikonan[i][2] == True:
            print("nobat raygiri: " + etelaate_bazi.bazikonan[i][0])
            for k in range(etelaate_bazi.tedad_bazikon):
                if etelaate_bazi.bazikonan[k][2] == True and i != k:
                    print(str(k + 1) + "." + etelaate_bazi.bazikonan[k][0])
            while True:
                ray = input("be kodam bazikon ray midahid? ")
                if ray.isdecimal() == True:
                    ray = int(ray)
                    if ray > 0 and ray <= etelaate_bazi.tedad_bazikon:
                        if etelaate_bazi.bazikonan[ray - 1][2] == True and ray - 1 != i:
                            tedad_ray[ray - 1] += 1
                            break
                        else:
                            print("entekhab eshtebah ast")
                    else:
                        print("shomare eshtebah ast")
                else:
                    print("adad vared konid")
    bazikonan_defaie = []
    for i in range(etelaate_bazi.tedad_bazikon):
        if etelaate_bazi.bazikonan[i][2] == True:
            if tedad_ray[i] * 2 >= bazikonan.tedad_bazikon_zende:
                bazikonan_defaie.append(i)
    if len(bazikonan_defaie) > 0:
        print("bazikonan dar defaie:")
        for i in range(len(bazikonan_defaie)):
            print(etelaate_bazi.bazikonan[bazikonan_defaie[i]][0])
        for i in range(len(bazikonan_defaie)):
            print("defaie bazikon: " + etelaate_bazi.bazikonan[bazikonan_defaie[i]][0])
            input("baraye edame enter bezanid: ")
        ray_nahayi = []
        for i in range(etelaate_bazi.tedad_bazikon):
            ray_nahayi.append(0)
        for i in range(etelaate_bazi.tedad_bazikon):
            if etelaate_bazi.bazikonan[i][2] == True:
                defaie_ast = False
                for k in range(len(bazikonan_defaie)):
                    if i == bazikonan_defaie[k]:
                        defaie_ast = True
                if defaie_ast == False:
                    print("nobat raygiri: " + etelaate_bazi.bazikonan[i][0])
                    for k in range(len(bazikonan_defaie)):
                        print(str(k + 1) + "." + etelaate_bazi.bazikonan[bazikonan_defaie[k]][0])
                    while True:
                        ray = input("be kodam bazikon ray midahid? ")
                        if ray.isdecimal() == True:
                            ray = int(ray)
                            if ray > 0 and ray <= len(bazikonan_defaie):
                                shomare = bazikonan_defaie[ray - 1]
                                ray_nahayi[shomare] += 1
                                break
                            else:
                                print("shomare eshtebah ast")
                        else:
                            print("adad vared konid")
        bishtarin_ray = 0
        entekhab_shode = -1
        mosavi = False
        for i in range(len(bazikonan_defaie)):
            shomare = bazikonan_defaie[i]
            if ray_nahayi[shomare] > bishtarin_ray:
                bishtarin_ray = ray_nahayi[shomare]
                entekhab_shode = shomare
                mosavi = False
            elif ray_nahayi[shomare] == bishtarin_ray and ray_nahayi[shomare] > 0:
                mosavi = True
        if entekhab_shode != -1 and mosavi == False:
            bazikonan.hazf_bazikon(entekhab_shode)
            print("bazikon hazf shod: " + etelaate_bazi.bazikonan[entekhab_shode][0])
        else:
            print("hich bazikoni hazf nashod")
    else:
        print("hich bazikoni be defaie naraft")
