##n=int(input("enter the no of:"))
##p = 0
##a = 0
##for i in range(n):
##    stu = input(f"student {i} is:")
##    if stu == "p":
##        p+=1
##    else:
##        a+=1
##print("=======student report==========")
##print("total",n)
##print("present",p)
##print("absent",a)

'''n = int(input())
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end =" " )
    for j in range(i):
        print("*",end = " ")
    print()'''


'''n = int(input())

for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()'''  # left angle


'''n =  int(input("enter"))
for i in range(n):
    for j in range(n):
        print("*",end = " " )
    print()''' #square

'''n = int(input())
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end =" " )
    for j in range(2*i-1):
        print("*",end = " ")
    print()'''#PYRAMID


'''n = int(input("Enter number of rows: "))

for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()
### reverse right angle''' #REVERSE



#atm


'''user = input("Enter user (c/b/e): ").lower()
pwd = int(input("Enter password: "))

if user == "c" and pwd == 1234:
    while True:
        balance = 100000
        print("\n======= ATM MENU =======")
        print("1. Check balance")
        print("2. Withdraw money")
        choice = input("Enter your choice (1/2): ")

        if choice == "1":
            print("Your current balance is", balance)
        elif choice == "2":
            withdraw = int(input("Enter withdraw amount: "))
            if withdraw <= balance:
                balance -= withdraw
                print("Remaining balance:", balance)
            else:
                print("Insufficient balance")
        
        else:
            print("Invalid choice! Choose 1/2")
elif user == "b" and pwd == 9876:
    while True:
        balance = 150000
        print("\n======= ATM MENU =======")
        print("1. Check balance")
        print("2. Withdraw money")
        choice = input("Enter your choice (1/2): ")

        if choice == "1":
            print("Your current balance is", balance)
        elif choice == "2":
            withdraw = int(input("Enter withdraw amount: "))
            if withdraw <= balance:
                balance -= withdraw
                print("Remaining balance:", balance)
            else:
                print("Insufficient balance")
        
        else:
            print("Invalid choice! Choose 1/2")
else:
    print("Invalid user or password")'''









'''def op():
    a = int(input("number a value:"))
    b = int(input("number b value:"))
    choice = int(input("enter 1/2/3:"))
    if choice == 1:
                 print("addition",a+b)
    elif choice == 2:
        print("sub",a-b)
    elif choice == 3:
        print("mul",a*b)
    else:
        print("Invaild")
op()'''


'''def add():
    print(a+b)
def sub():
    print(a-b)
def mul():
    print(a*b)
a = int(input("enter a"))
b = int(input("enter b"))
while True:
    option = int(input("choice 1/2/3"))
    if option == 1:
        add()
    elif option == 2:
        sub()
    elif option == 3:
        mul()'''
    




'''def bill():
    n = int(input("enter no of person"))
    total = int(input("total amount"))
    p = total/n
    print("per head:",p)
bill()'''



'''n = int(input("persons"))
t = int(input("total"))
p = t//n
print(f"per person",p)
print("per head:{}".format(t//n))
print(f"per head {t//n}")'''






'''def g(cake,price):
    print("cake is %s" %cake)
   print("price is %.2f"%price)
g("suagr",100)    


def g(cake = "rice",quailty = 500g ,price = 500):
    print("cake is %s" %cake)
    print("quailty is %s" %quailty)
    print("price is %.2f"%price)
g()



def g(cake,price = 500):
    print("cake is %s" %cake)
    print("price is %.2f"%price)
g("suagr") 


def g(cake = "dal",price): #non def arg follows def arg
    print("cake is %s" %cake)
    print("price is %.2f"%price)
g(100)'''




#train ticket



'''def ticket_price():
    org_tic = 1000
    n = input("Choose male/female: ")

    if n == "male":
        age = int(input("Enter the age: "))
        if age >= 60:
            print("You have 30% discount. Total amount =", org_tic - (org_tic * 0.3))
        else:
            print("Total amount =", org_tic)
    elif n == "female":
        age = int(input("Enter the age: "))
        if age >= 60:
            print("You have 50% discount. Total amount =", org_tic - (org_tic * 0.5))
        else:
            print("You have 30% discount. Total amount =", org_tic - (org_tic * 0.3))
    else:
        print("Invalid choice")
while True:
    ticket_price()'''


##print(max(1,2,3,4,5,6,7,8,9))
##print(min(1,2,3,4,5,6,7,8,9))
##a = 1,2
##print(sum(a))



##n = int(input("enter the no of students"))
##lst = []
##for i in range(1,n+1):
##    l = int(input(f"enter the stu {i} marks:"))
##    lst.append(l)  
##print("higthest marks :",max(lst))
##print("lowest  marks :",min(lst))
##print("total marks :",sum(lst))
##print("avg marks:",sum(lst)/n)



#bmi

##h = float(input("enter the ur heigth in cm"))
##h = h/100
##w = float(input("enter ur weigth in kg"))
##bmi = w/h**2
##if bmi <= 18.5:
##    print("ur under weigth")
##elif bmi >=18.5 or bmi <= 24.5:
##    print("nrml weigth")
##elif bmi >=24.5 or bmi<=29.5:
##    print("over weigth")
##elif bmi >= 30:
##    print("obsity")
##else:
##    print("invaild")
##
##
##+++++++++++++++++++++




#time nd random

import random
import time
for i in range(10):
    a =random.randint(0,10)
    print(a)
    time.sleep(2)
          

