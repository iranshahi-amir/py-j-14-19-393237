





def bardasht(hesab):
    mablagh_bardasht = int(input("mablagh bardasht ra vared konid: "))
    if mablagh_bardasht <= hesab[0]:
        hesab[0] -= mablagh_bardasht
        print("bardasht ba movafaghiat anjam shod")
    else:
        print("mojody hesab kafi nist")