





asansor = [0, 0]

while True:
    menu_asansor = input("1.Entekhab tabaghe 2.Namayesh tabaghe 3.bargasht be sefr 4.Exit: ")

    while True:
        match menu_asansor:

            case "1":
                tabaghe_maghsad = int(input("Tabaghe maghsad ra vared konid: "))

                if tabaghe_maghsad >= 0 and tabaghe_maghsad <= 10:

                    if tabaghe_maghsad > asansor[0]:
                        asansor[1] += tabaghe_maghsad - asansor[0]
                        print("asansor be samt bala harekat mikonad")

                    elif tabaghe_maghsad < asansor[0]:
                        asansor[1] += asansor[0] - tabaghe_maghsad
                        print("asansor be samt payin harekat mikonad")

                    else:
                        print("Shoma dar hamin tabaghe hastid")

                    asansor[0] = tabaghe_maghsad
                    print("Tabaghe feli:", asansor[0])

                else:
                    print("Tabaghe vared shode eshtebah ast")

                break

            case "2":
                print("Tabaghe feli:", asansor[0], "\nTedad harekat:", asansor[1])
                break

            case "3":
                asansor[1] += asansor[0]
                asansor[0] = 0
                print("asansor be tabaghe sefr bargasht", "\nTedad harekat:", asansor[1])
                break

            case "4":
                print("Barname be payan resid")
                break

            case _:
                print("eshtebah vared kadid")
                break

    if menu_asansor == "4":
        break