





import tolid_mahsool
import forosh_mahsool
import mojoodi_anbar
import mohasebe_daramad
import mohasebe_hazine
import gozaresh_roozane
karkhone = [0, 0, 0, 0, 0]
while True:
    menu_karkhone = input("1.Tolid mahsool 2.Foroosh mahsool 3.Barresi mojoodi anbar 4.Mohasebe daramad 5.Mohasebe hazine tolid 6.Gozaresh roozane 7.Exit: ")

    match menu_karkhone:
        case "1":
            tolid_mahsool.tolid_mahsool(karkhone)
        case "2":
            forosh_mahsool.forosh_mahsool(karkhone)
        case "3":
            mojoodi_anbar.mojoodi_anbar(karkhone)
        case "4":
            mohasebe_daramad.mohasebe_daramad(karkhone)
        case "5":
            mohasebe_hazine.mohasebe_hazine(karkhone)
        case "6":
            gozaresh_roozane.gozaresh_roozane(karkhone)
        case "7":
            print("Barname be payan resid")
            break
        case _:
            print("entekhab eshtebah ast")
