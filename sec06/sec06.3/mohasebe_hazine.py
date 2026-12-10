





def mohasebe_hazine(masraf_bargh):
    if masraf_bargh[0] < 0:
        print("masraf bargh ra eshtebah vared kardid")
    elif 0 <= masraf_bargh[0] < 100:
        masraf_bargh[1] = 500000
        print("hazine kol: ", masraf_bargh[1], "T")
    elif 100 <= masraf_bargh[0] <= 300:
        masraf_bargh[1] = 1000000
        print("hazine kol: ", masraf_bargh[1], "T")
    else:
        masraf_bargh[1] = 1500000
        print("hazine kol: ", masraf_bargh[1], "T")