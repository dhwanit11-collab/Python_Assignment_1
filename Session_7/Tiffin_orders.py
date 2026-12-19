total_tiffins=0
cost=0
while True:
    name=input("Enter name or 'Stop' to finish:-")
    print("1.Regular\n","2.Jain\n","3.Special")
    plan=int(input("Enter the no.of plan:-"))
    if name=="Stop":
        print("Thank you")
        break
    else:        
        if plan==1:
            cost+=60
        elif plan==2:
            cost+=70
        elif plan==3:
            cost+=80
        else:
            print("Wrong Number")
        tiffins=int(input("Ener the no.of tiifins:-"))
        total_tiffins+=tiffins
        if total_tiffins>=20:
            print("Kitchen full")
            break    

print("Total amount of tiffins:-",total_tiffins)