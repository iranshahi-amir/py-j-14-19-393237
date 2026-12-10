





def namayesh_sabad_kharid(shop):
    print("Sabad kharid:")
    
    for i in range(1, 5):
        match i:
            case 1:
                if shop[2] > 0:
                    print("Tedad laptop:", shop[2])
            case 2:
                if shop[3] > 0:
                    print("Tedad mouse:", shop[3])
            case 3:
                if shop[4] > 0:
                    print("Tedad keyboard:", shop[4])
            case 4:
                if shop[5] > 0:
                    print("Tedad monitor:", shop[5])