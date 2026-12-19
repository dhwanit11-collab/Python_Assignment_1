l1=["The Lost Kingdom","Mystery Of The Stars","Journey To Mars","The Hidden World","Magic Of Time","The Last Warrior","Secrets Of Ocean","Dreams Of Future"]
while True:
    print("1.Show the List")
    print("2.Issue a book")
    print("3.Add a book")
    print("4.Remove the last book")
    print("5.Exit")
    print("6.Sort the shelf")
    a=int(input("Enter the number:-"))
    if a==1:
        for i in l1:
            print(i)
    elif a==2:
        b=input("Enter the title of the book:-")
        l1.remove(b)
    elif a==3:
        b=input("Enter the title of the new book:-")
        l1.insert(0,b)
    elif a==4:
        l1.pop()
    elif a==5:
        print("Thank You")
        break
    elif a==6:
        for i in sorted(l1,reverse=True):
            print(i)
        l1.sort()
        for i in l1:
            print(i)
    else:
        print("Wrong Number")