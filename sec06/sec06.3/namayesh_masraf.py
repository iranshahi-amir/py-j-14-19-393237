





def namayesh_masraf(masraf_bargh):
    print("masraf bargh: ", masraf_bargh[0])

    if masraf_bargh[0] < 0:
        print("masraf bargh ra eshtebah vared kardid")
    elif 0 <= masraf_bargh[0] < 100:
        print("masraf bargh kam ast")
    elif 100 <= masraf_bargh[0] <= 300:
        print("masraf bargh monaseb ast")
    else:
        print("masraf bargh ziad ast")