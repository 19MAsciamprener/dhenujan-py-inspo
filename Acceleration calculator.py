Input = str()
ChangeInV = float()
TimeTaken = float()


Input = str(input("What do you want?"))

if (Input == "Acceleration"):
    ChangeInV = float(input("What was the change in velocity? (m/s)"))
    TimeTaken = float(input("How long did it take? (s)"))
    



Acceleration = (ChangeInV / TimeTaken)

print (Acceleration , "m/s^2")