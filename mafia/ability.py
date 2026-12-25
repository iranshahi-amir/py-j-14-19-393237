





import etelaate_bazi
def tavanayi_doctor():
    etelaate_bazi.shomare_save = -1
    shomare_doctor = -1
    for i in range(etelaate_bazi.tedad_bazikon):
        if etelaate_bazi.bazikonan[i][1] == "doctor" and etelaate_bazi.bazikonan[i][2] == True:
            shomare_doctor = i
    if shomare_doctor != -1:
        print("nobat doctor")
        for i in range(etelaate_bazi.tedad_bazikon):
            if etelaate_bazi.bazikonan[i][2] == True:
                print(str(i + 1) + "." + etelaate_bazi.bazikonan[i][0])
        print("0.ensseraf")
        while True:
            entekhab = input("kodam bazikon ra save mikonid? ")
            if entekhab.isdecimal() == True:
                entekhab = int(entekhab)
                if entekhab == 0:
                    break
                if entekhab > 0 and entekhab <= etelaate_bazi.tedad_bazikon:
                    if etelaate_bazi.bazikonan[entekhab - 1][2] == True:
                        if entekhab - 1 == shomare_doctor:
                            if etelaate_bazi.tedad_save_doctor < 2:
                                etelaate_bazi.tedad_save_doctor += 1
                                etelaate_bazi.shomare_save = entekhab - 1
                                print("doctor khod ra save kard")
                                break
                            else:
                                print("emkan nadarad khod ra save konid")
                        else:
                            etelaate_bazi.shomare_save = entekhab - 1
                            print("bazikon save shod")
                            break
                    else:
                        print("bazikon hazf shode ast")
                else:
                    print("shomare eshtebah ast")
            else:
                print("adad vared konid")
def tavanayi_karagah():
    shomare_karagah = -1
    for i in range(etelaate_bazi.tedad_bazikon):
        if etelaate_bazi.bazikonan[i][1] == "karagah" and etelaate_bazi.bazikonan[i][2] == True:
            shomare_karagah = i
    if shomare_karagah != -1:
        print("nobat karagah")
        for i in range(etelaate_bazi.tedad_bazikon):
            if etelaate_bazi.bazikonan[i][2] == True and i != shomare_karagah:
                print(str(i + 1) + "." + etelaate_bazi.bazikonan[i][0])
        print("0.ensseraf")
        while True:
            entekhab = input("kodam bazikon ra estelam mikonid? ")
            if entekhab.isdecimal() == True:
                entekhab = int(entekhab)
                if entekhab == 0:
                    break
                if entekhab > 0 and entekhab <= etelaate_bazi.tedad_bazikon:
                    if etelaate_bazi.bazikonan[entekhab - 1][2] == True and entekhab - 1 != shomare_karagah:
                        naghsh = etelaate_bazi.bazikonan[entekhab - 1][1]
                        if naghsh == "godfather":
                            if etelaate_bazi.tedad_estelam_godfather == 0:
                                print("natije: shahrvand")
                            else:
                                print("natije: mafia")
                            etelaate_bazi.tedad_estelam_godfather += 1
                        elif naghsh == "silencer" or naghsh == "mafia sade":
                            print("natije: mafia")
                        else:
                            print("natije: shahrvand")
                        break
                    else:
                        print("entekhab eshtebah ast")
                else:
                    print("shomare eshtebah ast")
            else:
                print("adad vared konid")
def tavanayi_silencer():
    shomare_silencer = -1
    for i in range(etelaate_bazi.tedad_bazikon):
        if etelaate_bazi.bazikonan[i][1] == "silencer" and etelaate_bazi.bazikonan[i][2] == True:
            shomare_silencer = i
    if shomare_silencer != -1:
        if etelaate_bazi.tedad_silence > 0:
            print("nobat silencer")
            for i in range(etelaate_bazi.tedad_bazikon):
                if etelaate_bazi.bazikonan[i][2] == True:
                    print(str(i + 1) + "." + etelaate_bazi.bazikonan[i][0])
            print("0.ensseraf")
            while True:
                entekhab = input("kodam bazikon ra silence mikonid? ")
                if entekhab.isdecimal() == True:
                    entekhab = int(entekhab)
                    if entekhab == 0:
                        break
                    if entekhab > 0 and entekhab <= etelaate_bazi.tedad_bazikon:
                        if etelaate_bazi.bazikonan[entekhab - 1][2] == True:
                            etelaate_bazi.bazikonan[entekhab - 1][3] = True
                            etelaate_bazi.tedad_silence -= 1
                            print("bazikon silence shod")
                            break
                        else:
                            print("bazikon hazf shode ast")
                    else:
                        print("shomare eshtebah ast")
                else:
                    print("adad vared konid")
        else:
            print("emkan silence tamam shode ast")