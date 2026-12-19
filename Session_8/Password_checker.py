a=input("Enter the password:-")
print(len(a))
print(a[0])
print(a[-1])
print(a[::-1])
digit=0
uppercase=0
lowercase=0
special=0
for i in a:
    if i.isdigit():
        digit+=1
    elif i.isupper():
        uppercase+=1
    elif i.islower():
        lowercase+=1
    else:
        special+=1
print(digit)
print(lowercase)
print(uppercase)
print(special)

if len(a)>8 and (digit>0 or lowercase>0  or lowercase>0 or special>0):
    print("It is Strong Password")
elif len(a)>6 and (digit>0 or lowercase>0  or lowercase>0):
    print("It is Medium Password")
else:
    print("It is a weak password")
masked_password=a[:2]+"*"*(len(a)-4)+a[-2:]
print(masked_password)