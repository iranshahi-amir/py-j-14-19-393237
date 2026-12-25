





import safhe_bazi
import barande
bazikon = "x"
tedad_harekat = 0
edame_bazi = True
def ghavanin():
    global bazikon
    global tedad_harekat
    global edame_bazi
    while edame_bazi == True:
        safhe_bazi.namayesh_safhe()
        print("nobat bazikon: " + bazikon)
        shomare_khane = input("shomare khane ra vared konid: ")
        match shomare_khane:
            case "1":
                shomare_khane = 0
            case "2":
                shomare_khane = 1
            case "3":
                shomare_khane = 2
            case "4":
                shomare_khane = 3
            case "5":
                shomare_khane = 4
            case "6":
                shomare_khane = 5
            case "7":
                shomare_khane = 6
            case "8":
                shomare_khane = 7
            case "9":
                shomare_khane = 8
            case _:
                print("shomare vared shode eshtebah ast")
                continue
        if safhe_bazi.dooz[shomare_khane] == "x" or safhe_bazi.dooz[shomare_khane] == "o":
            print("in khane ghablan entekhab shode ast")
        else:
            safhe_bazi.dooz[shomare_khane] = bazikon
            tedad_harekat += 1
            barande.baresi_barande()
            if barande.barande == True:
                safhe_bazi.namayesh_safhe()
                print("bazikon " + bazikon + " barande shod")
                edame_bazi = False
            elif tedad_harekat == 9:
                safhe_bazi.namayesh_safhe()
                print("bazi mosavi shod")
                edame_bazi = False
            else:
                if bazikon == "x":
                    bazikon = "o"
                else:
                    bazikon = "x"
