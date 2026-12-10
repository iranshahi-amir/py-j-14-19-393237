





def tolid_mahsool(karkhone):
    tedad_tolid = int(input("Tedad tolid ra vared konid: "))
    if tedad_tolid > 0:
        karkhone[0] += tedad_tolid
        karkhone[1] += tedad_tolid
        karkhone[4] += tedad_tolid * 50000
        print("Mahsool tolid shod")
        print("Mojoodi:", karkhone[0])
    else:
        print("Tedad bayad bishtar az sefr bashad")
