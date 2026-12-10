




from sabt_masraf import sabt_masraf
from mohasebe_hazine import mohasebe_hazine
from namayesh_masraf import namayesh_masraf
masraf_bargh = [0, 0, 0]
while True:
    menu_masraf_bargh = input("1.masraf bargh 2.mohasebe hazine 3.namayesh masraf 4.exit: ")
    match menu_masraf_bargh:
        case "1":
            sabt_masraf(masraf_bargh)
            continue
        case "2":
            mohasebe_hazine(masraf_bargh)
            continue
        case "3":
            namayesh_masraf(masraf_bargh)
            continue
        case "4":
            break