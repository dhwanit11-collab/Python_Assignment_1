a=["Veg Sandwich","Masala Dosa","Pizza","Vadapav","Dabeli","Panipuri","Paratha","Pasta"]
count=0
for i in a:
    count +=1
    print(str(count)+"."+ i)
b=[30,40,50,60,70,80,90,100]
sum=0
for i in b:
    sum=sum+i
counts=0
for i in b:
    if i>60:
        count+=1
print("Sum is",sum)
print("Dishes cost above 60 is",count)

for i in range(1,7):
    print("Day "+str(i)+" discount is",str(5*i))

board_name="Green Valley"
vowel=0
space=0
for i in board_name:
    if i in "aieouAEIOU":
        vowel+=1
    if i==" ":
        space+=1
print("Total spaces",space)
print("Total vowels",vowel)