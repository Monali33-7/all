Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#operations
#arthimetic
a =7
b = 18
a+b
25
a_b
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    a_b
NameError: name 'a_b' is not defined
a-b
-11
a*b
126
\
a//b
0
a/b
0.3888888888888889
a%b
7
a**b
1628413597910449
b**a
612220032
#assigiment
a = 5
b = 6
a+=b
a
11
b = 3
a-=b
b
3
b+=a
b
11
b+=3
b
14
b*=1
b
14
b/=2
b
7.0
b//=7
b
1.0
b = 49
b%=7
b
0
#comparsion
a = 5
b = 1
a<b
False
a>b
True
a<=b
False
a>=b
True
a!=b
True
a==b
False
b>a
False
b>=a
False
b!=a
True
True
True
#logical
a = 6
b = 12
a<b and a>b
False
b>a and b<a
False
a<b and b>a
True
a<=b and a>=b
False
a!=b and a==b
False
a<b or b>a
True
a>b or a<B
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    a>b or a<B
NameError: name 'B' is not defined. Did you mean: 'b'?
a>b or a<b
True
a!=b or a==b
True
a=b not a!=b
SyntaxError: invalid syntax
not true
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> not True
False
>>> not False
True
>>> #identify
>>> #identify
>>> a = 6
>>> if type(a) is int:
...     print("it is int")
... 
...     
it is int
>>> 
>>> if type(a) is not int:
...     print("true")
... 
...     
>>> 
>>> a =  True
>>> if type(a) is bool
SyntaxError: expected ':'
>>> if type(a) is bool:
...     print("its bool")
... 
...     
its bool
>>> #membership
>>> b = 2,3,4,5,6,7,8
>>> if 3 in b:
...     print("here")
... 
...     
here
>>> if 9 not in b:
...     print("not here")
... 
...     
not here
>>> if 2 not in b:
...     print("here")
... 
...     
>>> 
>>> #bitwise
...     
