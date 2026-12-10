






def shoro_azmoon(azmoon, soal_azmoon, javab_azmoon):
    if azmoon[1] == True:
        print("Shoma ghablan azmoon dadid")
    else:
        azmoon[1] = True
        azmoon[0] = 0
        for i in range(1, 16):
            soal = soal_azmoon[i-1]
            javab_dorost = javab_azmoon[i-1]
            while True:
                javab = input(soal)
                if javab == "1" or javab == "2" or javab == "3" or javab == "4":
                    if javab == javab_dorost:
                        print("Javab dorost ast")
                        azmoon[0] += 2
                    else:
                        print("Javab eshtebah ast")
                        azmoon[0] -= 1
                    break
                else:
                    print("eshtebah vared kardid")
