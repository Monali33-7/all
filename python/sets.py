Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets     an unordered collection of unique elements. Sets are primarily used to eliminate duplicate values , mutable
a = {3,5.7,"python",6+7j,True,False)
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
a = {3,5.7,"python",6+7j,True,False}
a
{False, True, 3, 'python', 5.7, (6+7j)}
type(a)
<class 'set'>
a = {1,23,4,5,5,66,1,23,4}
a
{1, 66, 4, 5, 23}
a = {1,2,3,4,5}
a.add(10)
a
{1, 2, 3, 4, 5, 10}
#issubset
a = {1,2,3,4,5,6}
b = {4,5}
b.issubset(a)
True
a.issubset(b)
False
#issuperset
a = {1,2,3,4,5,6}
b = {4,5}
a.superset(b)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    a.superset(b)
AttributeError: 'set' object has no attribute 'superset'. Did you mean: 'issuperset'?
a.issuperset(b)
True
b.issuperset(a)
False
#union
a = {1,2,3,4,5,6}
b = {4,5,7,8,9,10}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
#intersection
a = {1,2,3,4,5,6}
b = {4,5,7,8,9,10}
a.intersection(b)
{4, 5}
#update
# old set will be deleted in union old set wont delete
a = {1,2,3,4,5,6}
b = {4,5,7,8,9,10}
a.update(b)
a
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
#in union when we call "a" previous set will return but in update the new set will appeer
#differnce
a = {1,2,3,4,5,6}
b = {4,5,7,8,9,10}
a.difference(b)
{1, 2, 3, 6}
b.difference(a)
{8, 9, 10, 7}
#symmetric diff
a = {1,2,3,4,5,6}
b = {4,5,7,8,9,10}
a.symmetric_difference(b)
{1, 2, 3, 6, 7, 8, 9, 10}
b.symmetric_difference(a)
{1, 2, 3, 6, 7, 8, 9, 10}
#symmetri diff update
a = {1,2,3,4,5,6}
b = {4,5,7,8,9,10}
a.symmetric_difference_update(b)
a
{1, 2, 3, 6, 7, 8, 9, 10}
b
{4, 5, 7, 8, 9, 10}
b.symmetric_difference_update(a)
a
{1, 2, 3, 6, 7, 8, 9, 10}
b
{1, 2, 3, 4, 5, 6}
a = {1,2,3,4,5,6}
b = {4,5,7,8,9,10}
a.intersection_update(b)
a
{4, 5}
b
{4, 5, 7, 8, 9, 10}
b.intersection_update(a)
a
{4, 5}
b
{4, 5}
#pop
a = {1,2,3,4,5,6}
a.pop(1)
Traceback (most recent call last):
  File "<pyshell#65>", line 1, in <module>
    a.pop(1)
TypeError: set.pop() takes no arguments (1 given)
#copy
a = {1,2,3,4,5,6}
a.copy()
{1, 2, 3, 4, 5, 6}
>>> #clear
>>> a.clear()
>>> a
set()
>>> b = set()
>>> #add
>>> b.add(70)
>>> b
{70}
>>> #cant add more than 1 value in add
>>> #pop
>>> b.pop()
70
>>> a = {1,2,3,4,5,6}
>>> a.pop()
1
>>> #remove
>>> a.remove(4)
>>> a
{2, 3, 5, 6}
>>> #discard
>>> a = {1,2,3,4,5,6}
>>> a.discard(5)
>>> q
Traceback (most recent call last):
  File "<pyshell#87>", line 1, in <module>
    q
NameError: name 'q' is not defined
>>> a
{1, 2, 3, 4, 6}
>>> a = {1,2,3,4,5,6}
>>> len(a)
6
>>> #no count(), no index()
>>> #disjoint
>>> a = {1,2,3,4,5,6}
>>> b = {7,8,9}
>>> a.isdisjoint(b)
True
>>> a = {1,2,3,4,5,6}b = {4,5,7,8,9,10}
SyntaxError: invalid syntax
>>> a = {1,2,3,4,5,6}
>>> b = {4,5,7,8,9,10}
>>> a.isdisjoint(b)
False
>>> # true if 2 sets has compltety diff values
