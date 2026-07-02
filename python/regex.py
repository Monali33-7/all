#regex(regular expression)
#regex are powerfull tools(modules) embedded in python which mainly used to find a pattern within given str or stmts or files and we mainly use it for text manipulation

#rstring
'''a = r"hi\nhlo\tgm\n"
print(a)'''


#compile() , search(), findall(),split(),sub()
#sequence charcters
'''
/w = matches alphanumeric
/W = matches non alphanumeric
/d = matches any digit
/D = matched non - digit
/s = rep white spaces
/S = rep non - white spaces'''


import re
#a = "cat bat cup butter1 cook brake catch batch"

#b = re.compile(r"b\w\w")
'''print(b)'''

'''search()'''
##c = b.search(a)
##print(c)
##
##c = re.search(r"c\w+",a)
##print(c)

'''findall()'''
##d = re.findall(r"b\w+",a)
##print(d)

#d = re.findall(r"c\w+",a)
#print(d)

'''split()'''
#b = re.split(r"a",a)
#print(b)

#c = re.split(r"\s",a)
#print(c)

'''sub()'''
#d = re.sub(r"a","o",a)
#print(d)

'''digit()'''

#a = "12,3,4,py"
#c = re.findall(r"\d+",a)
#print(c)
