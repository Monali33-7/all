Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#slicing
#+Ve , -ve
#+ve
a = "codegnan"
a[0:4}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['

a[0:4]
'code'
a[4:7]
'gna'
a[4:8]
'gnan'
a[:8]
'codegnan'
a[:4]
'code'
a = "work until u succed"
a[5:11]
'until '
>>> a[5:10]
'until'
>>> a[12:12]
''
>>> a[12:13]
' '
>>> a[12:14]
' s'
>>> a[11:12]
'u'
>>> a[0:5]
'work '
>>> a[13:18}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
>>> a[13:18]
'succe'
>>> a[13:]
'succed'
>>> b = "codegnan it solutions"
>>> b[5:9]
'nan '
>>> 
>>> b[4:9]
'gnan '
>>> b[13:]
'olutions'
>>> b[12:]
'solutions'
>>> b[12:20]
'solution'
>>> #-ve
>>> a = "i am learning python "
>>> a[-16]
'l'
>>> a[-16:-11]
'learn'
>>> a[-7:]
'python '
>>> b = "i love python"
>>> b[-11:-7]
'love'
>>> b[-6]
'p'
>>> b[-6:]
'python'
