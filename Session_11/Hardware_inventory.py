stock={"Laptop":"5","Tablet":"4","Iphone":"3","Android":"6","Ipad":"7"}
print(stock)
for i,j in stock.items():
    print("Items is ",i)
    print("Values is ",j)
price={"Laptop":"50000","Tablet":"40000","Iphone":"30000","Android":"60000","Ipad":"70000"}
while True:
    print("1.Sale\n2.Exit\n3.Restock\n4.Report\n")
    a=int(input("Enter the number:-"))
    if a==1:
        b=input("Enter name of item:-")
        c=int(input("Enter the no. of quantity:-"))
        if b in stock:
            if int(stock[b])>(c):
                stock[b]=int(stock[b])-c
                total=c*int(price[b])
                print("Total Bill:-",total)
            else:
                print("Insufficent Items")
        else:
            print("Item not available")
    elif a==2:
        break
    elif a==3:
        b=input("Enter name of item:-")
        c=int(input("Enter units to restock:-"))
        if b in stock:
            stock[b]=stock[b]+c
        else:
            d=int(input("Enter price of new item:-"))
            stock[b]=c
            price[b]=d
            print("Updated units of",b,":",stock[b])
    elif a==4:
        for items,units in stock.items():
            if units<10:
                print(items,":",units)
        print("Total Units:",sum(stock.values()))
        print(*stock.keys())
    else:
        print("Wrong number")
