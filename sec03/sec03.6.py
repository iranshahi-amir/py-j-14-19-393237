






nomre = 0
azmoon_anjam_shode = False

while True:
    menu_azmoon_estekhdam = input("1.shoro azmoon 2.namayesh natije 3.shoro dobare azmoon 4.exit: ")

    while True:
        match menu_azmoon_estekhdam:

            case "1":
                menu_azmoon_shoro = input("1.shoro azmoon 2.bargasht be menu asli: ")

                match menu_azmoon_shoro:

                    case "1":
                        if azmoon_anjam_shode == True:
                            print("Shoma ghablan azmoon dadid")
                            break
                        else:
                            azmoon_anjam_shode = True
                            nomre = 0

                            for i in range(1, 16):

                                if i == 1:
                                    soal = "Kodam gozine baraye modiryat zaman monaseb tar ast? 1.Takhir 2.Barname rizi 3.ajale bi dalil 4.Bi barnamegi: "
                                    javab_dorost = "2"

                                elif i == 2:
                                    soal = "Agar 5 kar 2 saat zaman bebarad, 10 kar chand saat zaman mibard? 1.2 2.3 3.4 4.5: "
                                    javab_dorost = "3"

                                elif i == 3:
                                    soal = "Kodam gozine neshan dahande amniat dar ramz oboor ast? 1.123456 2.password 3.Ramz ghavi va motefavet 4.Tarikhe tavalod: "
                                    javab_dorost = "3"

                                elif i == 4:
                                    soal = "Dar moghabele ba moshtari narazi che bayad kard? 1.Bi tavajohi 2.Gosh dadan be moshkel 3.Bazgasht dadan 4.Bahone avardan: "
                                    javab_dorost = "2"

                                elif i == 5:
                                    soal = "Hasele 15 * 4 chand mishavad? 1.45 2.50 3.60 4.65: "
                                    javab_dorost = "3"

                                elif i == 6:
                                    soal = "Kodam gozine baraye ersal email estefade mishavad? 1.Browser 2.Email 3.Calculator 4.Paint: "
                                    javab_dorost = "2"

                                elif i == 7:
                                    soal = "Agar emrooz doshanbe bashad, 3 rooz bad che rooz ast? 1.Chaharshanbe 2.Panjshanbe 3.Jome 4.Shanbe: "
                                    javab_dorost = "2"

                                elif i == 8:
                                    soal = "Kodam gozine baraye kar teami mohem ast? 1.Hamkari 2.Reghabat manfi 3.Bi tavajohi 4.Tanha kar kardan: "
                                    javab_dorost = "1"

                                elif i == 9:
                                    soal = "Hasele 100 / 4 chand ast? 1.20 2.25 3.30 4.40: "
                                    javab_dorost = "2"

                                elif i == 10:
                                    soal = "Kodam barname baraye neveshtan matn monaseb ast? 1.Word 2.Paint 3.Calculator 4.Camera: "
                                    javab_dorost = "1"

                                elif i == 11:
                                    soal = "Dar moghabele ba etelaate mahremane che bayad kard? 1.Eshterak ba hame 2.Negahdari az etelaat 3.Enteshar dar internet 4.Pak kardan bedoon ejaze: "
                                    javab_dorost = "2"

                                elif i == 12:
                                    soal = "Agar 3 daftar 90 toman bashad, gheymat har daftar chand ast? 1.20 2.25 3.30 4.35: "
                                    javab_dorost = "3"

                                elif i == 13:
                                    soal = "Kodam gozine baraye peygiri karha monaseb ast? 1.Sabt nakardan 2.Barname rizi va peygiri 3.Faramooshi 4.Takhir: "
                                    javab_dorost = "2"

                                elif i == 14:
                                    soal = "Kodam gozine yek nokte amniati ast? 1.Baz kardan link nashenas 2.Ersal ramz oboor 3.Barresi manbae link 4.Nasb barname namotabar: "
                                    javab_dorost = "3"

                                elif i == 15:
                                    soal = "Agar saat 9 sobh kar shoroo shavad va 8 saat edame dashte bashad, saat payan chand ast? 1.15 2.16 3.17 4.18: "
                                    javab_dorost = "3"

                                while True:
                                    javab = input(soal)

                                    if javab == "1" or javab == "2" or javab == "3" or javab == "4":

                                        if javab == javab_dorost:
                                            print("Javab dorost ast")
                                            nomre += 2
                                        else:
                                            print("Javab eshtebah ast")
                                            nomre -= 1

                                        break

                                    else:
                                        print("eshtebah vared kardid")

                            break

                    case "2":
                        break

                    case _:
                        print("eshtebah vared kardid")
                        break

            case "2":
                if azmoon_anjam_shode == False:
                    print("Hanooz azmoon nadadid")
                else:
                    print("Nomre shoma:", nomre)

                    if nomre > 20:
                        print("ghabool shodid")
                    elif nomre >= 15:
                        print("Niazmand barresi")
                    else:
                        print("Shoma mardood shodid")

                break

            case "3":
                nomre = 0
                azmoon_anjam_shode = False
                print("Azmoon az aval amade shod")
                break

            case "4":
                print("Barname be payan resid")
                break

            case _:
                print("eshtebah vared kardid")
                break

    if menu_azmoon_estekhdam == "4":
        break