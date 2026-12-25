





import etelaate_bazi
import ability
import bazikonan
def shab():
    etelaate_bazi.shomare_kill = -1
    etelaate_bazi.shomare_save = -1
    shomare_mafia = -1
    for i in range(etelaate_bazi.tedad_bazikon):
        if etelaate_bazi.bazikonan[i][2] == True:
            if etelaate_bazi.bazikonan[i][1] == "godfather":
                shomare_mafia = i
    if shomare_mafia == -1:
        for i in range(etelaate_bazi.tedad_bazikon):
            if etelaate_bazi.bazikonan[i][2] == True:
                if etelaate_bazi.bazikonan[i][1] == "silencer":
                    shomare_mafia = i
    if shomare_mafia == -1:
        for i in range(etelaate_bazi.tedad_bazikon):
            if etelaate_bazi.bazikonan[i][2] == True:
                if etelaate_bazi.bazikonan[i][1] == "mafia sade":
                    shomare_mafia = i
    if shomare_mafia != -1:
        print("mafia bidar shod")
        for i in range(etelaate_bazi.tedad_bazikon):
            if etelaate_bazi.bazikonan[i][2] == True:
                print(str(i + 1) + "." + etelaate_bazi.bazikonan[i][0])
        print("0.ensseraf")
        while True:
            entekhab = input("kodam bazikon ra kill mikonid? ")
            if entekhab.isdecimal() == True:
                entekhab = int(entekhab)
                if entekhab == 0:
                    break
                if entekhab > 0 and entekhab <= etelaate_bazi.tedad_bazikon:
                    if etelaate_bazi.bazikonan[entekhab - 1][2] == True:
                        etelaate_bazi.shomare_kill = entekhab - 1
                        break
                    else:
                        print("bazikon hazf shode ast")
                else:
                    print("shomare eshtebah ast")
            else:
                print("adad vared konid")
    ability.tavanayi_silencer()
    ability.tavanayi_doctor()
    ability.tavanayi_karagah()
    if etelaate_bazi.shomare_kill != -1:
        if etelaate_bazi.shomare_kill == etelaate_bazi.shomare_save:
            print("doctor save kard")
        else:
            bazikonan.hazf_bazikon(etelaate_bazi.shomare_kill)
            print("bazikon hazf shod: " + etelaate_bazi.bazikonan[etelaate_bazi.shomare_kill][0])
    else:
        print("emshab mafia kasi ra kill nakard")