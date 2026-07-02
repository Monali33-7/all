Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#conversions
#int
int(8)
8
int(7.6)
7
int("hi")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("hi")
ValueError: invalid literal for int() with base 10: 'hi'
int(2j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(2j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
#float
float(2)
2.0
float(3.8)
3.8
float(7.8j)
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float(7.8j)
TypeError: float() argument must be a string or a real number, not 'complex'
float("hlo")
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float("hlo")
ValueError: could not convert string to float: 'hlo'
float(True)
1.0
float(False)
0.0
#str
>>> str(1)
'1'
>>> str(3.7)
'3.7'
>>> str("hello")
'hello'
>>> str(e+7j)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    str(e+7j)
NameError: name 'e' is not defined
>>> str(7j)
'7j'
>>> str(True)
'True'
>>> str(False)
'False'
>>> #complex
>>> complex(1)
(1+0j)
>>> complex(2.3)
(2.3+0j)
>>> complex("helo")
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    complex("helo")
ValueError: complex() arg is a malformed string
>>> complex(9j)
9j
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> #bool
>>> bool(1)
True
>>> bool(2.3)
True
>>> bool("hi")
True
>>> bool(5j)
True
>>> bool(True)
True
>>> bool(False)
False
