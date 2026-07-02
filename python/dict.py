Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict
a = {"name" : "tanjiro","age": 17, "month":"sept"}
type(A)
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    type(A)
NameError: name 'A' is not defined. Did you mean: 'a'?
type(a)
<class 'dict'>
a.keys()
dict_keys(['name', 'age', 'month'])
a.values()
dict_values(['tanjiro', 17, 'sept'])
a.items()
dict_items([('name', 'tanjiro'), ('age', 17), ('month', 'sept')])
a = {"city":"vja","state": "ap"}
a.update
<built-in method update of dict object at 0x0000020EDCF57E00>
a.update({"distict":"NTR"})
a
{'city': 'vja', 'state': 'ap', 'distict': 'NTR'}
a.update({"area":"prasadampadu","centre":"SER"})
a
{'city': 'vja', 'state': 'ap', 'distict': 'NTR', 'area': 'prasadampadu', 'centre': 'SER'}
a.update({"area":"prasadampadu"},{"centre":"SER"})
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.update({"area":"prasadampadu"},{"centre":"SER"})
TypeError: update expected at most 1 argument, got 2
#set default
a = {"day":"Sunday","date":"4/6"}
a.setdefault("time",12)
12

a
{'day': 'Sunday', 'date': '4/6', 'time': 12}
#get
a = {"name":"nezuko","mail":"nezukodemon@demon.com"}
a.get("name")
'nezuko'
#highth avthadi ans
a.get("nezuko
      
SyntaxError: unterminated string literal (detected at line 1)
a.get("nezuko")
      
a
      
{'name': 'nezuko', 'mail': 'nezukodemon@demon.com'}
a.get("nezuko")
      
a
      
{'name': 'nezuko', 'mail': 'nezukodemon@demon.com'}
a["name"]
      
'nezuko'
a.get("mail")
      
'nezukodemon@demon.com'
#pop
      
a = {"name":"nezuko","mail":"nezukodemon@demon.com"}
      
a.pop("mail")
      
'nezukodemon@demon.com'
a
      
{'name': 'nezuko'}
a.item()
      
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    a.item()
AttributeError: 'dict' object has no attribute 'item'. Did you mean: 'items'?
a.popitem() #delete last item
      
('name', 'nezuko')
a
      
{}
a = {"name":"nezuko","mail":"nezukodemon@demon.com","num":123456789,"area":"japan"}
      
a.copy()
      
{'name': 'nezuko', 'mail': 'nezukodemon@demon.com', 'num': 123456789, 'area': 'japan'}
>>> a.clear()
...       
>>> a
...       
{}
>>> a = {"name":"nezuko","mail":"nezukodemon@demon.com","num":123456789,"area":"japan"}
...       
>>> len(a)
...       
4
>>> a = {"name":"nezuko","mail":"nezukodemon@demon.com","num":123456789,"area":"japan","name":"nezuko"}
...       
>>> a
...       
{'name': 'nezuko', 'mail': 'nezukodemon@demon.com', 'num': 123456789, 'area': 'japan'}
>>> a = {"name":"nezuko","mail":"nezukodemon@demon.com","num":123456789,"area":"japan","name":"rengoku"}
...       
>>> a
...       
{'name': 'rengoku', 'mail': 'nezukodemon@demon.com', 'num': 123456789, 'area': 'japan'}
>>> a = {"name":"nezuko","mail":"nezukodemon@demon.com","num":123456789,"area":"japan","name1":"rengoku"}
...       
>>> a
...       
{'name': 'nezuko', 'mail': 'nezukodemon@demon.com', 'num': 123456789, 'area': 'japan', 'name1': 'rengoku'}
>>> a = {"name":"nezuko","mail":"nezukodemon@demon.com","num":123456789,"area":"japan","name1":"rengoku"}
...       
>>> a
...       
{'name': 'nezuko', 'mail': 'nezukodemon@demon.com', 'num': 123456789, 'area': 'japan', 'name1': 'rengoku'}
>>> a = {"id":[1,12,23],"name":["tanjiro","nezuko","zenishu"],"age":[16,17,19]}
...       
>>> a
...       
{'id': [1, 12, 23], 'name': ['tanjiro', 'nezuko', 'zenishu'], 'age': [16, 17, 19]}
>>> a.keys()
...       
dict_keys(['id', 'name', 'age'])
>>> a.values()
...       
dict_values([[1, 12, 23], ['tanjiro', 'nezuko', 'zenishu'], [16, 17, 19]])
>>> a.items()
...       
dict_items([('id', [1, 12, 23]), ('name', ['tanjiro', 'nezuko', 'zenishu']), ('age', [16, 17, 19])])
