Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #tuple
>>> a=(5,6.4,"hlo",3+6j,True,False)
>>> #immutable cant change
>>> a.count()
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    a.count()
TypeError: tuple.count() takes exactly one argument (0 given)
>>> a.count(True)
1
>>> len(a)
6
>>> a.index("hlo")
2
>>> type(a)
<class 'tuple'>
