#fibonacci sequence
#Written by Mattia A.
import time

Num1 = int(1)
Num2 = int(1)
FinalNumber = int()
x = int(0)


while (x != 1):
    
    
    FinalNumber = (Num1 + Num2)
    print (FinalNumber)
    Num1 = (FinalNumber)
    
    
    time.sleep (0.1)
    
    
    FinalNumber = (Num1 + Num2)
    print (FinalNumber)
    Num2 = (FinalNumber)
    
    
    time.sleep (0.1)