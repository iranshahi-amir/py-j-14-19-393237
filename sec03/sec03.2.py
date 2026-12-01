




bilit_ady = 100000
bilit_vip = 200000
tedad_bilit_ady = 0
tedad_bilit_vip = 0
while True:
    menu_cinema = input("1.bilit ady 2.bilit vip 3.factor 4.exit: ")
    match menu_cinema:
        case "1":
            tedad_bilit = int(input("tedad bilit ra vared konid: "))
            tedad_bilit_ady += tedad_bilit
            print("baray etmam kharid be menu factor beravid")
            continue
        case "2":
            tedad_bilit = int(input("tedad bilit ra vared konid: "))
            tedad_bilit_vip += tedad_bilit
            print("baray etmam kharid be menu factor beravid")
            continue
        case "3":
            tedad_kol_bilit = tedad_bilit_ady + tedad_bilit_vip
            mablagh_bilit_ady = tedad_bilit_ady * bilit_ady
            mablagh_bilit_vip = tedad_bilit_vip * bilit_vip
            mablagh_kol = mablagh_bilit_ady + mablagh_bilit_vip
            if tedad_kol_bilit > 5:
                mablagh_nahayi = mablagh_kol * 0.85
            else:
                mablagh_nahayi = mablagh_kol
            takhfif = mablagh_kol - mablagh_nahayi
            print("Tedad kol bilit:", tedad_kol_bilit)
            print("Mablagh bilit adi:", mablagh_bilit_ady)
            print("Mablagh bilit VIP:", mablagh_bilit_vip)
            print("Takhfif:", takhfif)
            print("Mablagh nahayi:", mablagh_nahayi)
            break
        case "4":
            break


