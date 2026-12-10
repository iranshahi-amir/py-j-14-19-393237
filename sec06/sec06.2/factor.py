





def factor(bilit):
    tedad_kol_bilit = bilit[2] + bilit[3]
    mablagh_bilit_ady = bilit[2] * bilit[0]
    mablagh_bilit_vip = bilit[3] * bilit[1]
    mablagh_kol = mablagh_bilit_ady + mablagh_bilit_vip

    if tedad_kol_bilit > 5:
        mablagh_nahayi = mablagh_kol * 0.85
    else:
        mablagh_nahayi = mablagh_kol

    takhfif = mablagh_kol - mablagh_nahayi

    print("Tedad kol bilit:", tedad_kol_bilit,
      "\nMablagh bilit adi:", mablagh_bilit_ady,
      "\nMablagh bilit VIP:", mablagh_bilit_vip,
      "\nTakhfif:", takhfif,
      "\nMablagh nahayi:", mablagh_nahayi)