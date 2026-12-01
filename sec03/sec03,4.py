




emtiaz_joghrafia = 0
emtiaz_tarikh = 0
emtiaz_kol = 0
joghrafia_anjam_shode = False
tarikh_anjam_shode = False
while True:
    menu_mosabeghe = input("1.mosabeghe joghrafia 2.mosabeghe tarikh 3.moshahede emtiaz 4.namayesh rotbe 5.exit: ")
    while True:
        match menu_mosabeghe:
            case "1":
                menu_mosabeghe_joghrafia = input("1.aghaz mosabeghe 2.barghasht be menu asly: ")
                match menu_mosabeghe_joghrafia:
                    case "1":
                        if joghrafia_anjam_shode == True:
                            print("Shoma ghablan dar mosabeghe joghrafia sherkat kardeid")
                            break
                        else:
                            joghrafia_anjam_shode = True
                        for i in range(1, 11):

                            if i == 1:
                                soal = "Paytakht Iran kodam ast? 1.Tehran 2.Shiraz 3.Isfahan 4.Tabriz: "
                                javab_dorost = "1"

                            elif i == 2:
                                soal = "Bozorgtarin oghianus kodam ast? 1.Atlantic 2.Pacific 3.Indian 4.Arctic: "
                                javab_dorost = "2"

                            elif i == 3:
                                soal = "Japan dar kodam ghare gharar darad? 1.Afrika 2.Europa 3.Asia 4.America: "
                                javab_dorost = "3"

                            elif i == 4:
                                soal = "Paytakht France kodam ast? 1.London 2.Paris 3.Rome 4.Berlin: "
                                javab_dorost = "2"

                            elif i == 5:
                                soal = "Koh Everest dar kodam reshte koohist? 1.Alborz 2.Alps 3.Himalaya 4.Zagros: "
                                javab_dorost = "3"

                            elif i == 6:
                                soal = "Brazil dar kodam ghare gharar darad? 1.Asia 2.Afrika 3.Americaye Jonubi 4.Europa: "
                                javab_dorost = "3"

                            elif i == 7:
                                soal = "Paytakht Italy kodam ast? 1.Rome 2.Madrid 3.Athens 4.Vienna: "
                                javab_dorost = "1"

                            elif i == 8:
                                soal = "Kodom keshvar be shekl jazire ast? 1.Mongolia 2.Japan 3.Switzerland 4.Afghanistan: "
                                javab_dorost = "2"

                            elif i == 9:
                                soal = "Bozorgtarin keshvare jahan az nazar masahat kodam ast? 1.China 2.Russia 3.Canada 4.America: "
                                javab_dorost = "2"

                            elif i == 10:
                                soal = "Paytakht Turkey kodam ast? 1.Istanbul 2.Ankara 3.Izmir 4.Antalya: "
                                javab_dorost = "2"

                            while True:
                                javab = input(soal)

                                if javab == javab_dorost:
                                    emtiaz_joghrafia += 10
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
                        if tarikh_anjam_shode == True:
                            print("Shoma ghablan dar mosabeghe tarikh sherkat kardeid")
                            break
                        else:
                            tarikh_anjam_shode = True
                        for i in range(1, 11):

                            if i == 1:
                                soal = "Jange Jahani Aval dar che sali shoroo shod? 1.1914 2.1939 3.1945 4.1905: "
                                javab_dorost = "1"

                            elif i == 2:
                                soal = "Sakhte Takhte Jamshid dar dore kodam shah shoroo shod? 1.Khosro 2.Darush 3.Cyrus 4.Ardeshir: "
                                javab_dorost = "3"

                            elif i == 3:
                                soal = "Emperatoori Rome Gharbi dar che sali sooghoot kard? 1.395 2.476 3.622 4.1453: "
                                javab_dorost = "2"

                            elif i == 4:
                                soal = "Enghelabe France dar che sali shoroo shod? 1.1776 2.1789 3.1815 4.1848: "
                                javab_dorost = "2"

                            elif i == 5:
                                soal = "Kodom tamadon dar Mesre Bastan shekl gereft? 1.Rome 2.Mesr 3.Greece 4.China: "
                                javab_dorost = "2"

                            elif i == 6:
                                soal = "Divare Bozorge China baraye che hadafi sakhte shod? 1.Keshavarzi 2.Defa az hamleha 3.Tejarat 4.zibayi: "
                                javab_dorost = "2"

                            elif i == 7:
                                soal = "Napoleon Bonaparte marboot be kodam keshvar bood? 1.Italy 2.Germany 3.France 4.Spain: "
                                javab_dorost = "3"

                            elif i == 8:
                                soal = "Jange Jahani Dovom dar che sali payan yaft? 1.1942 2.1943 3.1944 4.1945: "
                                javab_dorost = "4"

                            elif i == 9:
                                soal = "Kodom tamadon az avalin tamadon haye beynolnahrein bood? 1.Sumer 2.Rome 3.Greece 4.Maya: "
                                javab_dorost = "1"

                            elif i == 10:
                                soal = "Esteglale America dar che sali elan shod? 1.1776 2.1789 3.1812 4.1865: "
                                javab_dorost = "1"

                            while True:
                                javab = input(soal)

                                if javab == javab_dorost:
                                    emtiaz_tarikh += 10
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
                emtiaz_kol = emtiaz_joghrafia + emtiaz_tarikh
                print("Emtiaz joghrafia:", emtiaz_joghrafia)
                print("Emtiaz tarikh:", emtiaz_tarikh)
                print("Emtiaz kol:", emtiaz_kol)
                break
            case "4":
                emtiaz_kol = emtiaz_joghrafia + emtiaz_tarikh

                if 150 < emtiaz_kol <= 200:
                    rotbe = "Tala"
                    print("Rotbe shoma:", rotbe)
                elif 100 < emtiaz_kol <= 150:
                    rotbe = "Noghre"
                    print("Rotbe shoma:", rotbe)
                elif 50 <= emtiaz_kol <= 100:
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


            
