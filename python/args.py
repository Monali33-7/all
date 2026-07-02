#* args  is used  to unpack the elements

'''a = [1,2,3,4,5,6,7]
print(a)
print(type(a))
print(*a)


a = (2,3,4,5,6,7)
print(a)
print(type(a))
print(*a)

a = {2,3,4,5,6,7}
print(a)
print(*a)

a = { "name" : "zoro", "age": 17 }
print(a)
print(*a)


a = "codegnan"
print(a)
print(*a)


a,b,c = 1,2,3,4,5
print(a)
print(b)
print(c) #error raise


a,*b,c = 1,2,3,4,5
print(a)
print(*b)
print(c) #cant give 2 *

a,b,c= "codegnan"
print(*a)
print(b)
print(c)# error

a,c = "co"
print(a)
print(*c)

a,*b,c = "codegnan"
print(a)
print(*b)
print(c)'''


# variavle length arg :  are automaticaly stores in tuple and to uses Star args

'''def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6)
b = [3,4,5,6,7]
check(*b)
c = (9,10,11)
check(*c)
d = {5,6,7,8,9}
check(*d)
e = {"year":2026,"month":"june"}
check(*e)'''

def check(*a):
    d = 1
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            
            d = d+i
            print(d)
check()
check(2,3,4,5,6)
check(3,4.5,6.7,8.9)
check(2,3,4.5,6,7.8,"hi")










