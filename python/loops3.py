'''a = ["python","codegnan","course"]

b = str(a)
print(b.upper())

''for i in a :
    print(i.upper(),end = " ") #a = [expr for var in collection/range] #no elif ijn list comp

a = ["vja","hyd","vzg"]
b = str(a)
print(b.title(),end=" " )

a = [2,3,4,5,6,8,12,13]
"""for i in a:
    print(i*i)"""

for i in range(0,16):
    print(i)


for i in range(22):
    if i%2==0:
        print(i)


b = [ i for i in range(21) if (i%2==0)]
print(b)


a = [i for i in range(16)]
print(a)

b = [ i*i for i in range(21) if (i%2==0)]
print(b)


fruits = ["apple","banana","kiwi","mango","grapes","berry"]
a = [ i for i in fruits if "a" not in i]
print(a)'''


##a = [i*i if i % 2 == 0 else i*5 for i in range(31)]
##print(a)


a = [1, 2, 3, 4, 5,6,7]
b = [5, 4, 3, 2, 1,0,-1]
c = [a[i] + b[i] for i in range(7)]
print(c)
