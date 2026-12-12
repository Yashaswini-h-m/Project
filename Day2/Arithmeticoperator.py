s1='78'
s2='22'
print(s1+s2)
print(int(s1)+int(s2))
print(s1+"Rs")
print(type(int(s1)+float(s2)))


#logical operators
port = 9000
port <2000 or port <4000
print(port <2000 or port <4000)

print(port)

#membership

s = '2,fast,range'
print('fast' in s)
print('slow' in s)




#conditional statements
a = 10
b = 5
if(a>b):
    print("a is greater than b")
else:
    print("a is not greater than b")


    n=input("Enter a number: ")
    if(n):
        print(f"You entered: {n}")
    else:
        print(f"No number entered")