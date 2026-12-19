a=int(input("Enter no. of rows:-"))
for i in range(0,a+1):
    print("*"*i)
print()

for i in range(a,0,-1):
    print(" "*(a-i),"*"*i)
print()