





def forosh_mahsool(karkhone):
    tedad_forosh = int(input("Tedad forosh ra vared konid: "))
    if tedad_forosh > 0:
        if tedad_forosh <= karkhone[0]:
            karkhone[0] -= tedad_forosh
            karkhone[2] += tedad_forosh
            karkhone[3] += tedad_forosh * 80000
            print("Forosh anjam shod")
            print("Mojoodi:", karkhone[0])
        else:
            print("Mojoodi kafi nist")
    else:
        print("Tedad bayad bishtar az sefr bashad")

