





mosabeghe = [0, 0, 0, False, False]

soal_joghrafia = [
    "Paytakht Iran kodam ast? 1.Tehran 2.Shiraz 3.Isfahan 4.Tabriz: ",
    "Bozorgtarin oghianus kodam ast? 1.Atlantic 2.Pacific 3.Indian 4.Arctic: ",
    "Japan dar kodam ghare gharar darad? 1.Afrika 2.Europa 3.Asia 4.America: ",
    "Paytakht France kodam ast? 1.London 2.Paris 3.Rome 4.Berlin: ",
    "Koh Everest dar kodam reshte koohist? 1.Alborz 2.Alps 3.Himalaya 4.Zagros: ",
    "Brazil dar kodam ghare gharar darad? 1.Asia 2.Afrika 3.Americaye Jonubi 4.Europa: ",
    "Paytakht Italy kodam ast? 1.Rome 2.Madrid 3.Athens 4.Vienna: ",
    "Kodom keshvar be shekl jazire ast? 1.Mongolia 2.Japan 3.Switzerland 4.Afghanistan: ",
    "Bozorgtarin keshvare jahan az nazar masahat kodam ast? 1.China 2.Russia 3.Canada 4.America: ",
    "Paytakht Turkey kodam ast? 1.Istanbul 2.Ankara 3.Izmir 4.Antalya: "
]

javab_joghrafia = ["1", "2", "3", "2", "3", "3", "1", "2", "2", "2"]

soal_tarikh = [
    "Jange Jahani Aval dar che sali shoroo shod? 1.1914 2.1939 3.1945 4.1905: ",
    "Sakhte Takhte Jamshid dar dore kodam shah shoroo shod? 1.Khosro 2.Darush 3.Cyrus 4.Ardeshir: ",
    "Emperatoori Rome Gharbi dar che sali sooghoot kard? 1.395 2.476 3.622 4.1453: ",
    "Enghelabe France dar che sali shoroo shod? 1.1776 2.1789 3.1815 4.1848: ",
    "Kodom tamadon dar Mesre Bastan shekl gereft? 1.Rome 2.Mesr 3.Greece 4.China: ",
    "Divare Bozorge China baraye che hadafi sakhte shod? 1.Keshavarzi 2.Defa az hamleha 3.Tejarat 4.zibayi: ",
    "Napoleon Bonaparte marboot be kodam keshvar bood? 1.Italy 2.Germany 3.France 4.Spain: ",
    "Jange Jahani Dovom dar che sali payan yaft? 1.1942 2.1943 3.1944 4.1945: ",
    "Kodom tamadon az avalin tamadon haye beynolnahrein bood? 1.Sumer 2.Rome 3.Greece 4.Maya: ",
    "Esteglale America dar che sali elan shod? 1.1776 2.1789 3.1812 4.1865: "
]

javab_tarikh = ["1", "3", "2", "2", "2", "2", "3", "4", "1", "1"]

while True:
    menu_mosabeghe = input("1.mosabeghe joghrafia 2.mosabeghe tarikh 3.moshahede emtiaz 4.namayesh rotbe 5.exit: ")
    while True:
        match menu_mosabeghe:
            case "1":
                menu_mosabeghe_joghrafia = input("1.aghaz mosabeghe 2.barghasht be menu asly: ")
                match menu_mosabeghe_joghrafia:
                    case "1":
                        if mosabeghe[3] == True:
                            print("Shoma ghablan dar mosabeghe joghrafia sherkat kardeid")
                            break
                        else:
                            mosabeghe[3] = True
                        for i in range(1, 11):
                            soal = soal_joghrafia[i-1]
                            javab_dorost = javab_joghrafia[i-1]

                            while True:
                                javab = input(soal)

                                if javab == javab_dorost:
                                    mosabeghe[0] += 10
                                    print("Javab dorost ast! 10 emtiaz gereftid")
                                    break

                                elif javab == "1" or javab == "2" or javab == "3" or javab == "4":
                                    print("Javab eshtebah ast!")
                                    break

                                else:
                                    print("Voroodi namotabar ast! Dobare talash konid")

                        break

                    case "2":
                        break

            case "2":
                menu_mosabeghe_tarikh = input("1.aghaz mosabeghe 2.barghasht be menu asly: ")
                match menu_mosabeghe_tarikh:
                    case "1":
                        if mosabeghe[4] == True:
                            print("Shoma ghablan dar mosabeghe tarikh sherkat kardeid")
                            break
                        else:
                            mosabeghe[4] = True
                        for i in range(1, 11):
                            soal = soal_tarikh[i-1]
                            javab_dorost = javab_tarikh[i-1]

                            while True:
                                javab = input(soal)

                                if javab == javab_dorost:
                                    mosabeghe[1] += 10
                                    print("Javab dorost ast! 10 emtiaz gereftid")
                                    break

                                elif javab == "1" or javab == "2" or javab == "3" or javab == "4":
                                    print("Javab eshtebah ast!")
                                    break

                                else:
                                    print("Voroodi namotabar ast! Dobare talash konid")

                        break
                    case "2":
                        break

            case "3":
                mosabeghe[2] = mosabeghe[0] + mosabeghe[1]
                print("Emtiaz joghrafia:", mosabeghe[0])
                print("Emtiaz tarikh:", mosabeghe[1])
                print("Emtiaz kol:", mosabeghe[2])
                break

            case "4":
                mosabeghe[2] = mosabeghe[0] + mosabeghe[1]

                if 150 < mosabeghe[2] <= 200:
                    rotbe = "Tala"
                    print("Rotbe shoma:", rotbe)
                elif 100 < mosabeghe[2] <= 150:
                    rotbe = "Noghre"
                    print("Rotbe shoma:", rotbe)
                elif 50 <= mosabeghe[2] <= 100:
                    rotbe = "boronz"
                    print("Rotbe shoma:", rotbe)
                else:
                    rotbe = "Bedoon medal"
                    print("Rotbe shoma:", rotbe)

                break

            case "5":
                print("bername baste shod")
                break

    if menu_mosabeghe == "5":
        break