attempt=0
unlocked=False
while attempt<3 and unlocked==False:
    name=input("ENter the name:-")
    if name=="fest2026":
        unlocked=True
        print("Gate unlocked")
    else:
        print("Wrong Code")
        attempt +=1
if attempt==3:
    print("Gate Locked")