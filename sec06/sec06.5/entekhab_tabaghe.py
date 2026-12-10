






def entekhab_tabaghe(asansor):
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
