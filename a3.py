print("select a ride:")
print("option 1. bike")
print("option 2. car")

choice = int(input("enter your choice:"))

if( choice == 1):
    print("What type of BIKE???")
    print("SCOOTY.\n")
    print("SCOTER.\n")
    choice2 = int(input("please Enter your choice2: "))
    if choice2 ==1:
        print("you have selected a SCOOTY")
    else:
        print("You have selected a SCOTER")

elif( choice == 2):
    print("What type of CAR???")
    print("SEDAN.\n")
    print("XUV.\n")
    choice2 = int(input("please Enter your choice2"))
    if choice2 ==1:
        print("you have selected a SEDAN")
    else:
        print("You have selected a XUV")

else:
    print("wrong inforation!!!")