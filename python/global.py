#GLOBAL and local  variable
#variable inside and outisde the fn is called global and local variables.
#it defined above the fn and is accessible to tthe entire global space is called global variable. a variable defined inside the fn is called local variable


##a = 3
##def check():
##    print("inside",a)
##check()
##print("outsid",a)


##a = 2
##def check():
##    a = 5
##    a = a**2
##    print("inside",a)
##check()    




##a = 4
##def check():
##    a =3
##    print("inside",a)
##    a = 10
##    print("update",a+5)
##    b = 12
##    b = b+a
##    print("value of b",b)
##check()
##print(a)
##print(b)#loceal variable cant acccess outside raise error ]



#when user want to access the global variable inside the fn directly and carry forword the updated value  even outside the fn then we need to use global keyword

##a = 4
##def final():
##    global a,b
##    print("inside",a)
##    a = 5
##    print("update",a)
##    b = 13
##    b = b+a
##    print("b value",b)
##final()
##print("value",a)
##print("value",b)



#generators
#no tuple comphances in above cases if we remove thoso [] and keep () and the outcome is generator

##a =  [i for i in range(16)]
##print(a)
##print(type(a))
##
##      
##a = (i for i in range(16))
##print(a)
###print(*a)
##print(type(a))
##print(list(a))
###print(tuple(a))
###print(set(a))      
##      

#generator is also a fn which can be used as an iterator (loop) by producing grp of values , where is use yeild keybord
# yeild vs return : return will terimate the  fn where as yeild can pass the fn go on with every succeive iteration


##a,b = [int(x) for x in input("enter the values").split(",")]
##def data(a,b):
##    while a< b :
##        #yield a
##        a = a+1
##       # yield a
##        return a
###print(*data(a,b))        
##print(data(a,b))


def mygen():
    #return "python"
    #return "java"
    #return "c"
    return "python","java","c"
#print(mygen()) # only 1st return
print(*mygen())





































           
