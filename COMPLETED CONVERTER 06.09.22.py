Miles = float()
Kilometers = float()
WhatToConvert = str()
EnteredPassword = str()
ProgramCloser = int()
#program variables ^^^

#PROGRAM NEEDS (NEXT LESSON): Add more units to convert

while (ProgramCloser != 1):




    while (EnteredPassword != "Password1"):
        EnteredPassword = str(input("Please enter a valid password"))

    #password protection ^^^

    print ("Welcome to my program!")
    WhatToConvert = str(input("Do you want to convert miles or kilometers (or end the program)?"))
        
     #asking user for unit to convert ^^^
     
    if (WhatToConvert == "kilometers"):
        Kilometers = float(input("Input kilometers to convert."))
        Miles = (Kilometers/1.6)
        print (Miles , "Miles")
     
    elif (WhatToConvert == "miles"):
        Miles = float(input("Input miles to convert."))
        Kilometers = (Miles*1.6)
        print (Kilometers , "Kilometers")
         
    elif (WhatToConvert == "end"):
        ProgramCloser = ProgramCloser + 1



    else:
        print ("Error!")
        print ("Please restart the program, and enter a valid unit to convert")
