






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


def joghrafia(mosabeghe):

    if mosabeghe[3] == True:
        print("Shoma ghablan dar mosabeghe joghrafia sherkat kardeid")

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
