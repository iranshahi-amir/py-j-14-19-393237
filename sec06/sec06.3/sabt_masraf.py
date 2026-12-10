





def sabt_masraf(masraf_bargh):
    masraf_bargh[0] = 0
    masraf_bargh[2] = int(input("tedad mah ra vared konid: "))

    for i in range(1, masraf_bargh[2] + 1):
        masraf = int(input("masraf mah ra vared konid: "))
        masraf_bargh[0] += masraf

    print("masraf bargh ba movofaghiat sabt shod")