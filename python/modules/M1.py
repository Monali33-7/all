'''if __name__=="__main__":
    a=[10,20,30,40,50]
    a.append("code")
    a.extend(["code"])
    print(a)'''

'''def dummy():
    if __name__=="__main__":
        print("this program is run as script")
    else:
        print("this program is run as module")
dummy()'''

'''import math
print(math.pi)
print(math.pi*3)
print(math.sqrt(3))
print(math.pow(2,2))
print(math.log(10))
print(math.sin(30))
print(math.cos(60))
print(math.tan(45))
print(math.ceil(6.9))
print(math.ceil(0.4))
print(math.floor(4.5))
print(math.factorial(5))'''

'''from math import pi,sqrt,log
print(pi)
print(sqrt(2))
print(log(20))'''

'''import sys
print(sys.path)

for i in sys.path:
    print(i)

print(sys.version)'''

'''import os
print(os.path)
print(os.getcwd())
#print(os.listdir())
#print(os.mkdir("may"))
print(os.chdir("C:\\Users\\bhanu\\Downloads"))
print(os.listdir())'''

#random module
#to generate random number in python,randint function is used this function is defined in random module
#python defines a set of functions that are used to generate or manipulate random numbers through the random module
#sample,randint,choice

'''import random
a=random.sample(range(10,50),10)
print(a)'''

#randint()
'''import random
a=random.randint(10,40)
print(a)'''

#choice()
'''import random
a=[10,20,30,40,50,60]
b=random.choice(a)
print(b)'''


#dice code

'''import random
while True:
    input("enter the roll of dice")
    a = random.randint(1,6)
    print(a)
    option = input("roll again?(y/n)")
    if option == "y":
        continue
    elif option == "n":
        break
    else:
        print("invail")'''


#calendar module

##import calendar
##y = 2026
##m = 6
##print(calendar.month(y,m))


##import calendar
##y = 2026
##print(calendar.calendar(y))




##import calendar
##y = int(input("yr"))
##m = int(input("mon"))
##print(calendar.month(y,m))

''' date time'''

##from datetime import date
##a = date.today()
##print(a)




##import datetime
##a = datetime.datetime.now()
##print(a)

'''epoich time'''

import time
a = time.time()
print(a)
'''epiovh'''

b = time.localtime(a)
print(b)
print(f"today date {b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f"time is {b.tm_hour}:{b.tm_min}:{b.tm_sec}")
print(f"day in week,day in yr , dst, {b.tm_wday}-{b.tm_yday}- {b.tm_isdst}")







