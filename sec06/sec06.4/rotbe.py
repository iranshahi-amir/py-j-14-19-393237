






def rotbe(mosabeghe):
    mosabeghe[2] = mosabeghe[0] + mosabeghe[1]

    if 150 < mosabeghe[2] <= 200:
        rotbe = "Tala"
    elif 100 < mosabeghe[2] <= 150:
        rotbe = "Noghre"
    elif 50 <= mosabeghe[2] <= 100:
        rotbe = "boronz"
    else:
        rotbe = "Bedoon medal"

    print("Rotbe shoma:", rotbe)
