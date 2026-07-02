Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#indxeing
a = "vijayawada"
a[2]
'j'
a[5]
'a'
a[1]+a[2]
'ij'
a[2]+a[3]+a[4]
'jay'
b = " i am a pirate"
b[9]
'i'
b[8]+b[9]+b[10]+b[11]+b[12]
'pirat'
b[8]+b[9]+b[10]+b[11]+b[12]+b[13]
'pirate'
b[-1]
'e'
b[0]+b[3]
' a'
b[0]+b[2]
'  '
a = "vijayawada is a royal city"
a[11]
'i'
a[10]
' '
a[9]
'a'
a[15]
' '
a[16]
'r'
a[16]+a[17]+a[18]+a[19]+a[20]
'royal'
a[21]+a[22]+a[23]+a[24]
' cit'
a[22]+a[23]+a[24]+a[25]
'city'
a[11]+a[12]
'is'
b = "vizag is a city of destiny"
a[11]
'i'
a[10]
' '
b[11]
'c'
b[11]+b[12]+b[13]+b[14]
'city'
b[19]
'd'
b[19]+b[20]
'de'
b[19]+b[20]+b[21]+b[22]+b[23]+b[24]+b[25]
'destiny'
>>> b[0]+b[1]+b[2]+b[3]+b[4]
'vizag'
>>> # -ve indexing
>>> a = "I am in python class"
>>> a[-5]
'c'
>>> a[-12]
'p'
>>> a[-12]+a[-11]+a[-10]+a[-9]+a[-8]+a[-7]
'python'
>>> a[-5]+a[-4]+a[-3]+a[-3]+a[-2]
'claas'
>>> 'claas'a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
SyntaxError: invalid syntax
>>> a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'class'
>>> a[-4]
'l'
>>> a[-15]
'i'
>>> a[-14]
'n'
>>> a[-18]+a[-17]
'am'
>>> b =
SyntaxError: invalid syntax
>>> b = "simple is better than complex"
>>> b[21]
' '
>>> b[22]
'c'
>>> b[22]+
KeyboardInterrupt
>>> b[22]+b[23]+b[24]
KeyboardInterrupt
>>> b[-6]
'o'
>>> b[-7]
'c'
>>> b[-7]+b[-6]
'co'
>>> b[-7]+b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'complex'
>>> # better -19 - -14
>>> #simple -29 to -24
