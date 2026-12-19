t1=("Rohit Sharma","Virat Kholi","Abhishek Sharma","Isahan Kishan","Vaibhav Soryavanshi","Jasprit Bumrah","Suryakumar Yadav","Asutosh Sharma","Butler","Smith","Kiran Polard")
print("Team Players:-")
print(t1[0:2])
print(t1[2:7])
print(t1[-3:])
print("Captain is")
print(t1[0])
print("Last Player is")
print(t1[-1])
print()
t2=(10,20,30,40,50,60,70,80,90,100,110)
print("Highest runs scorer:-")
highest=0
for i in t2:
    if i>highest:
        highest=i
a=t2.index(highest)
b=t1[a]
print(b)
print()
reserve=("Hardik Pandya","Tilak Verma","Shubman Gill")
full_squad=t1+reserve
for i in full_squad:
    print(i)
print()


a=list(t1)
a[6]=reserve[0]
t1=tuple(a)
total=0
for i in t1:
    print(i)
    print()
for i in t2:
    total=total+i
for i in range(len(t1)):
    print(t1[i]+"-"+str(t2[i]))
print("Total runs",total)