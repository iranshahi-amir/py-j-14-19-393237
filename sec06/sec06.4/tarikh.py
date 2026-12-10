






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


def tarikh(mosabeghe):

    if mosabeghe[4] == True:
        print("Shoma ghablan dar mosabeghe tarikh sherkat kardeid")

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
