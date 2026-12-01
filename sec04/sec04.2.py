





bilit = [100000, 200000, 0, 0]
while True:
    menu_cinema = input("1.bilit ady 2.bilit vip 3.factor 4.exit: ")
    match menu_cinema:
        case "1":
            tedad_bilit = int(input("tedad bilit ra vared konid: "))
            bilit[2] += tedad_bilit
            print("baray etmam kharid be menu factor beravid")
            continue
        case "2":
            tedad_bilit = int(input("tedad bilit ra vared konid: "))
            bilit[3] += tedad_bilit
            print("baray etmam kharid be menu factor beravid")
            continue
        case "3":
            tedad_kol_bilit = bilit[2] + bilit[3]
            mablagh_bilit_ady = bilit[2] * bilit[0]
            mablagh_bilit_vip = bilit[3] * bilit[1]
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