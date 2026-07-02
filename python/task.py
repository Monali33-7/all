Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a = [9,1,5,2,8,4,6,3,7,0]
>>> a1 = a[:5]
>>> a
[9, 1, 5, 2, 8, 4, 6, 3, 7, 0]
>>> a1
[9, 1, 5, 2, 8]
>>> a2 = a[5:10]
>>> a2
[4, 6, 3, 7, 0]
>>> a1.sort()
>>> a1
[1, 2, 5, 8, 9]
>>> a2.sort()
>>> a2
[0, 3, 4, 6, 7]
>>> a1.reverse
<built-in method reverse of list object at 0x0000025551FBEF80>
>>> a1.reverse()
>>> a1
[9, 8, 5, 2, 1]
>>> a2.reverse()
>>> a2
[7, 6, 4, 3, 0]
>>> a3 = a2+a1
>>> a3
[7, 6, 4, 3, 0, 9, 8, 5, 2, 1]
