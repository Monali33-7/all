# break - the break stmt is used to terimate the entire loop
# continue -  the continue stmt is skips the current iteartion and rest of the code will continue
# pass - the pass is null stmt is does ntg but syntacatly we need

# break

'''a = 10
while a>1:
    print(a)
    a = a-1
    if a == 6:
        break'''

'''a = 20
while a>5:
    a = a-1
    if a == 10:
        break
print(a)'''     #20 - 6


'''a = 20
while a>5:
    print(a)
    a = a-1
    if a == 10:
        break '''   #20 - 11


'''a = 20
while a>5:
    print(a)
    a = a-1
    if a == 8:
        break'''  #20- 9

'''for i in range(20):
    if i == 13:
        break
    print(i)'''  # 0- 12


'''for i in range(20):
    if i == 13:
        break
print(i)'''   #13


'''a = "python"
for i in a:
    if  i =="h":
        break
    print(i)'''  #pyt

#continue

'''a = 30
while a>10:
     a = a-1
     if a == 19:
         continue
     print(a)''' #29 10 skip 19

'''a = 40
while a>15:
     a = a-1
     if a == 25:
         continue
     print(a)''' #39 -15 skip 25

'''for i in range(25):
    if i ==17:
        continue
    print(i)''' #0 - 24 skip 17


'''a = "pythom"
for i in a:
    if i =="y":
        continue
    print(i)''' #pthon


#pass

'''a = 15
while a>10:
    print(a)
    a = a-1
    if a==14:
        pass''' # 15-11

'''for i in range(20):
    if i ==15:
        pass
    print(i)''' #0-19



'''for i in range(20):
    if i == 18:
        continue
    if i == 12:
        break
    print(i)'''

a  = int(input("enter the no of"))
p = 0
a = 0
for i in range(a):
    stu = input(f"student {i} is:")
    if stu == "p":
        p+=1
    else:
        a+=1
print("     student report     ")
print("total",a)
print("present",p)
print("absent",a)

    




