# FUNCTIONS:
# a function is a block of organized,reusable code and  i.e used to perform a single or multiple tasks
# python gives inbuilt fns like print, use can ur own fn also and these ar e caleed user define fns
#fn blocks begin with the keyword def follwed by fn name  and "()"(())


##a = 10
##b = 20
##print(a+b)
##print(a*b)
##print(a-b)


##def calci (a,b):
##    print(a+b)
##    print(a*b)
##    print(a-b)
##calci (1,2)
##calci(10,20)
    


##def calci (a,b):
##    print(a//b)
##    print(a%b)
##    print(a**b)
##calci(10,20)
##calci(5,10)



##while True:
##    def add ():
##        a = int(input())
##        b = int(input())
##        print(a+b)
##    add()    2


##while True:
##    def add ():
##        a = int(input())
##        b = int(input())
##        print(a+b)
##    add()



##def add ():
##    a = int(input())
##    b = int(input())
##    print(a+b)
##    add()
##add()    


##def fullname():
##    a = input("enter the 1st name")
##    b = input("enter the 2nd name")
##    print((a+" " +b).title())
##fullname()

#the def btw print and retrun print jst the shows the human user input in the cosole
#return the teriminate the fn and gives back a value for the fn


##def Details(id,name,mailid):
##    print(id,name,mailid)
##Details(id = "id",name="name",mailid = "mailid")
##Details(id = 20,name = "luffy",mailid = "luffy@gmail.com")
##Details(id = 30, name = "hemanth",mailid = "h@gmail.com")
##Details(40,"prasad","p@gmail.com")
##Details("shanks","s@gmail.com",50def swap(a,b):



'''a = 10
b = 20
a,b = b,a
print(a,b)'''


'''a=10
b=20
temp=a
a=b
b=temp
print(a)
print(b)'''

'''a=10
b=20
a=a+b
b=a-b
a=a-b
##print(a)
##print(b)
print("after a=%d,b=%d" %(a,b))'''

##def g(item,price):
##    print("item is %s" %item)
##    print("price is %.2f"%price)
##g("suagr",100)    


##def g(item = "rice",price = 500):
##    print("item is %s" %item)
##    print("price is %.2f"%price)
##g()



##def g(item,price = 500):
##    print("item is %s" %item)
##    print("price is %.2f"%price)
##g("suagr") 


def g(item = "dal",price): #non def arg follows def arg
    print("item is %s" %item)
    print("price is %.2f"%price)
g(100) 

