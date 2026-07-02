#builtin


a = "codegnan"


'''print(tuple(a))
print(list(a))
#print(dic(a))#raise  a error'''

'''b = dict.fromkeys(a)
print(b)

c = dict.fromkeys(a,"luffy")
print(c)

c["g"]="zoro"
print(c)'''

#eval()

##while True:
##    a = float(input("a"))
##    b = float(input("b"))
##    print(a+b)
      
##while True:
##    a = eval(input("a"))
##    b = eval(input("b"))
##    print(a+b)#string in  ""


#zip() we can combine multiple colllections into one collection

##a = [10,20,30]
##name = ["zoro","rocket","thor","loki"]
##print(a+name)


##b = zip(a,name)
##print(b)


##c = list(zip(a,name))
##print(c)


##c = tuple(zip(a,name))
##print(c)



#enumerate () = we can give counter to the collection


name = ["tony","steve","natasha","thor"]


##for i in range(len(name)):
##    print(i,name[i])

##b = list(enumerate(name))
##print(b)


'''b = list(enumerate(name,100))
print(b)

b = dict(enumerate(name))
print(b)

b = set(enumerate(name))
print(b)'''




#anomoymous : there are nameless fn and we use keyword called lamda to create anomoymous fns
'''def cal():
    x = 5
    y = 2*x+5
    print(y)
cal()

def f(x):
    print(2*x+5)
f(5) '''



#syntax a = lambda arg:expr

'''a = lambda x:2*x+5
print(a(5))

a = int(input("a value"))
b = lambda x : 2*x+5
print(b(a))

a = "python course"
b = lambda x: a.title()
print(b(a))'''


'''a = int(input())
b = int(input())
c = lambda a,b : a*b
print(c(a,b))


a = input("1st name")
b = input("2nd name")
c = lambda a,b :a+" "+b
print(c(a,b))'''

'''a,b = input("enter the name").split(",")
c = lambda a,b: (a+" "+b).title()
print(c(a,b))'''

#filter

'''a = [1,2,3,4,5,6,7,8,1,22,3,44]
'for i in a:
    if i%2==0:
        print(i)

b = list(filter(lambda x: x%2==0,a))
print(b)'''

'''a = {}
print(type(a))


a = set()
print(type(a))'''


'''a = [[],(),set(),{},"",None,4,6.7,"python",4+9j,True,False]
b = list(filter(None,a))
print(b)'''

#map() : each obj from a collection and forms a new collection

'''a = [2,3,4,5,6,7,8]
b = [1,4,7,9,13,16]
c = list(map(max,a,b))
print(c)

d = list(map(min,a,b))
print(d)'''


##a,b = input("enter").split(",")
##print(a,b)

##a,b = [x for x in input("data").split(",")]#[int(x)
##print(a+b)

##a,b = map(str,input("enter the name").split(","))
##print(a+b)


##a,b = map(int,input("enter the name").split(","))
##print(a+b)



##a = list(map(int,input("enter values").split(",")))
##print(a)


##a = set(map(int,input("enter values").split(",")))
##print(a)

##a = tuple(map(int,input("enter values").split(",")))
##print(a)

##a = list(map(str,input("enter values").split(",")))
##print(a)

##a = list(map(eval,input("enter values").split(",")))
##print(a)

##a = input("enter")
##b = dict(i.split(":") for i in a.split(","))
##print(b)




#ascii

'''print(chr(56))

print(chr(90))

print(chr(65))
print(chr(91))
print(chr(67))

#ord()


print(ord("a"))

print(ord("z"))
print(ord("A"))
print(ord("H"))'''

##for i in range(97, 123):
##    print(chr(i),end = " ")
##
##
##for i in range(65,91):
##    print(chr(i), end =" ")


a = "Monali"
for i in a:
    print(i,ord(i))
















































































































































































































































