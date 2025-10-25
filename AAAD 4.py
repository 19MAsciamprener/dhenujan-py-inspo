DogAge = int()
HumEq = int()


DogAge = int(input("Enter dog age"))




if (DogAge < 2):
    HumEq = (DogAge * 12)
    print (HumEq)
else:
    DogAge = (DogAge - 2)
    HumEq = (DogAge * 6)
    HumEq = (HumEq + 24)
    print (HumEq)