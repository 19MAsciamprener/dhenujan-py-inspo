Weekday = [0 , "Monday" , 1 ,"Tuesday" , 2 , "Wednesday" , 3 , "Thursday" , 4 , "Friday" , 5 , "Saturday" , 6 , "Sunday"]
UsrNum = int()


UsrNum = int(input("Enter Number:"))
for x in range (0 , len(Weekday)):
    if (UsrNum == Weekday[x]):
        print (Weekday[x + 1])

if (UsrNum > 6):
    print ("Error, number not valid")