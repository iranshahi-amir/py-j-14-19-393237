





def enteghal(hesab):
    shomare_hesab = int(input("shomare hesab maghsad ra vared konid: "))
    mablagh_enteghal_vajhe = int(input("mablagh enteghal vajhe ra vared konid: "))
    if mablagh_enteghal_vajhe <= hesab[0]:
        hesab[0] -= mablagh_enteghal_vajhe
        hesab[1] += mablagh_enteghal_vajhe
        print("enteghal vajhe ba movafaghiat be shomare hesab", shomare_hesab, "anjam shod")
    else:
        print("mojody hesab kafi nist")