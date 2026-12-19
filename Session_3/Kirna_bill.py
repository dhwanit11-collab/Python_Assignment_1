a=input("Enter name:-")
item_name=input("enter the item name:-")
quantity=int(input("Enter the quantity:-"))
price=float(input("Enter the price:-"))
print(a,"\t",item_name,"\t",quantity)
rate=0.05
gst=price*rate*quantity
print("total Gst",gst)
print("total=",int(gst+(price*quantity)))
#191.1 for 45.50 for 4 units
#315 for 150 for 2 units