a=int(input("Enter the distance:-"))
age=int(input("Enter your age:-"))
_class=input("Enter the travel class:-")
if _class=="SL":
    if age>=60:
        Total_Fare=0.80*a*0.6
    elif age<12:
        Total_Fare=0.80*a*0.5
elif _class=="2A":
    print("Total cost=",3.00*a)
elif _class=="3A":
    print("Total cost=",2.10*a)
else:
    print("Error")

print("Class is:-",_class)
print("Distance is:-",a)
print("Age is:-",age)
print("total cost",Total_Fare)
