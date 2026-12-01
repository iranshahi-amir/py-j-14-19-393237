





nomre = 0
azmoon_anjam_shode = False

while True:
    menu_azmoon_ranandeghi = input("1.Shoro azmoon 2.Namayesh natije 3.Exit: ")

    while True:
        match menu_azmoon_ranandeghi:

            case "1":
                if azmoon_anjam_shode == True:
                    print("Shoma ghablan azmoon dadid")
                    break

                else:
                    azmoon_anjam_shode = True
                    nomre = 0

                    for i in range(1, 11):

                        if i == 1:
                            soal = "Dar hengam ranandegi be kodam samt bayad tavajoh kard? 1.Rast 2.Chap 3.Har do samt 4.Faghat aghab: "
                            javab_dorost = "3"

                        elif i == 2:
                            soal = "Dar cheragh ghermez che bayad kard? 1.Edameye harekat 2.Tavaqof 3.Sorat ra ziad kardan 4.Boogh zadan: "
                            javab_dorost = "2"

                        elif i == 3:
                            soal = "Kamarband imeni baraye chist? 1.Zibaei 2.Kaheshe khatar dar tasadof 3.Afzaieshe sorat 4.Kaheshe masraf: "
                            javab_dorost = "2"

                        elif i == 4:
                            soal = "Dar havaye barani che bayad kard? 1.Sorat ra ziad kard 2.Fasele ra kam kard 3.Fasele ra bishtar kard 4.Tond ranandegi kard: "
                            javab_dorost = "3"

                        elif i == 5:
                            soal = "Agar ambolans ba cheragh va azhir nazdik shavad, che bayad kard? 1.Rah dad 2.Sorat ra ziad kard 3.Jologiri az harekat 4.Boogh zadan: "
                            javab_dorost = "1"

                        elif i == 6:
                            soal = "Estefade az mobile dar hengam ranandegi che natijei darad? 1.Tavajoh bishtar 2.Kaheshe tavajoh 3.Afzaieshe amniat 4.Hich tasiri nadarad: "
                            javab_dorost = "2"

                        elif i == 7:
                            soal = "Ghabl az taghire khat che bayad kard? 1.Bedoon barresi harekat kard 2.Faghat boogh zad 3.Ayeneha ra check kard 4.Sorat ra ziad kard: "
                            javab_dorost = "3"

                        elif i == 8:
                            soal = "Dar nazdiki khate aber piyade che bayad kard? 1.Sorat ra ziad kard 2.Amade tavaqof bood 3.Boogh zad 4.Bedoon tavaqof rad shod: "
                            javab_dorost = "2"

                        elif i == 9:
                            soal = "Dar sorat khab aloodgi hengam ranandegi che bayad kard? 1.Edameye ranandegi 2.Sorat ra ziad kard 3.Dar jay amn tavaqof kard 4.Panjere ra baz kard va edame dad: "
                            javab_dorost = "3"

                        elif i == 10:
                            soal = "Baraye jelogiri az tasadof che chizi mohem ast? 1.Raayat ghavanin 2.Sorat bala 3.Bi tavajohi 4.ranandegi ba khab: "
                            javab_dorost = "1"

                        while True:
                            javab = input(soal)

                            if javab == "1" or javab == "2" or javab == "3" or javab == "4":

                                if javab == javab_dorost:
                                    print("Javab dorost ast")
                                    nomre += 2
                                else:
                                    print("Javab eshtebah ast")

                                break

                            else:
                                print("eshtebah vared kardid")

                    print("Azmoon be payan resid")
                    break

            case "2":
                if azmoon_anjam_shode == False:
                    print("Hanooz azmoon nadadid")
                else:
                    print("Nomre shoma:", nomre)

                    if nomre >= 14:
                        print("Shoma ghabool shodid")
                    else:
                        print("Shoma mardood shodid")

                break

            case "3":
                print("Barname be payan resid")
                break

            case _:
                print("eshtebah vared kardid")
                break

    if menu_azmoon_ranandeghi == "3":
        break