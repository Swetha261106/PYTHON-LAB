s= input("Enter the sentence:")
u=0
l=0
d=0
for i in s:
    if i.isupper():
        u=u+1
    elif i.islower(): 
        l=l+1
    elif i.isdigit():
        d=d+1
print("No of upper cases:", u)
print ("No of lower cases:", l)
print ("No of digits:", d)
