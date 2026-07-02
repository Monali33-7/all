Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#join()
a = "java","python","sql"
"".join(a)
'javapythonsql'
" ".join(a)
'java python sql'
#formatting
a = 1
b = 2
print("the sum is:",a+b)
the sum is: 3
a = "python"
print("course name = ",a)
course name =  python
age = 13
print("age of the person,b")
age of the person,b
print("age of the person",b)
age of the person 2
print("age of the person",age)
age of the person 13
#concatation
a = "virat"
b = "kohli"
print(a+" "+b)
virat kohli
c = "nitish"
d = "kumar"
print(c.title()+" "+d.title())
Nitish Kumar
print((c+d).title())
Nitishkumar
print((c+" "+d).title())
Nitish Kumar
#format method
a = "dora"
b = "nora"
print("hi {}{}".format(a,b))
hi doranora
print("hi {} {}".format(a,b))
hi dora nora
print("hi {} hi {}".format(a,b))
hi dora hi nora
print("hi",a "hi",b)
SyntaxError: invalid syntax
print("hi",a ;"hi",b)
SyntaxError: invalid syntax
print("hi",(a,b))
hi ('dora', 'nora')
>>> print("hi {}\n hi {}".format(a,b))
hi dora
 hi nora
>>> #f string
...  
>>> a =
SyntaxError: invalid syntax
>>> a = "rohit"
>>> b = "sharma"
>>> print(f"yo[a} {b}")
SyntaxError: f-string: single '}' is not allowed
>>> print(f"yo {a} {b}")
yo rohit sharma
>>> b = "monkey"
>>> c = "luffy"
>>> print(f" watasiva {b} {c}")
 watasiva monkey luffy
>>> 
>>> a = 2
>>> b = 3
>>> print("multipication of {a} and {b}",a*b)
multipication of {a} and {b} 6
>>> print("multipication of {a} and {b}".format)
<built-in method format of str object at 0x0000016A75E51C50>
>>> print("multipication of {} and {}".format(a*b))
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    print("multipication of {} and {}".format(a*b))
IndexError: Replacement index 1 out of range for positional args tuple
>>> print("multipication of {} {}".format(a*b))
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    print("multipication of {} {}".format(a*b))
IndexError: Replacement index 1 out of range for positional args tuple
>>> IndexError: Replacement index 1 out of range for positional args tuple
SyntaxError: invalid syntax
>>> print("the product is{}".format(a*b))
the product is6
>>> print(f"the product is{a*b}")
the product is6
>>> c = a*b
>>> print("the product is{}".format(c))
the product is6
>>> print(f"the product is{c}")
the product is6
>>>
