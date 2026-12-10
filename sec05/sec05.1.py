





from os import system


list2 = []


while True:
    print("wlcome")
    while True:
        list1 = []
        user_name = input("user name ra vared konid: ")
        if user_name == "" or user_name.isspace() == True:
            system("cls")
            print("user name ra vared konid")
            continue
        else:
            print("user name sabt shod")
            list1.append(user_name)
            print(list1)
            break

    while True:
        password = input("password ra vared konid: ")
        if password == "" or password.isspace() == True:
            system("cls")
            print("password ra vared konid")
            continue
        else:
            print("password sabt shod")
            list1.append(password)
            print(list1)
            break

    while True:
        name = input("esmeto bego: ")
        if name == "" or name.isspace() == True:
            system("cls")
            print("esm ra vared konid")
            continue
        else:
            print("esm sabt shod")
            list1.append(name)
            print(list1)
            break

    while True:
        family = input("family ro bego: ")
        if family == "" or family.isspace() == True:
            system("cls")
            print("family ra vared konid")
            continue
        else:
            print("khosh amadid", name, family)
            list1.append(family)
            print(list1)
            break

    while True:
        phone = input("shomare tamas ra vared konid: ")

        if phone == "" or phone.isspace() == True or len(phone) != 11 or phone.startswith("09") == False:
            system("cls")
            print("shomre ra vared konid")
            continue
        else:
            print("shomare sabt shod")
            list1.append(phone)
            print(list1)
            break

    while True:
        kod_mely = (input("kod mely ra vared konid: "))
        if kod_mely == "" or kod_mely.isspace() == True or len(kod_mely) != 10:
            system("cls")
            print("kod mely ra vared konid")
            continue
        else:
            print("kod mely sabt shod")
            list1.append(kod_mely)

            print(list1)
            break

    while True:
        kod_posty = (input("kod posty ra vared konid: "))
        if kod_posty == "" or kod_posty.isspace() == True or len(kod_posty) != 10:
            system("cls")
            print("kod posty ra vared konid")
            continue
        else:
            print("kod posty sabt shod")
            list1.append(kod_posty)
            print(list1)
            list2.append(list1)
            print(list2)
            break