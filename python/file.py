#file handling
#write()
'''a = open("hi.txt","w")
a.write("codegnan")
a.close()'''


#append()
'''a = open("hi.txt","a")
a.write("\tHlo")
a.close()'''

'''a = open("hi.txt","w")
b = input("data")
a.write(b)
a.close()'''

#readline
'''a = open("hi.txt")
print(a.read())#it will display entire content
print(a.readline())#display the first line
print(a.readlines())#display entire with \n
print(a.read(6))#displa no of chars'''


#writelines()
'''a = open("hi.txt","w")
b = ["zoro","sasuke","eren","tangiro"]
a.writelines(b)
a.close()'''


'''a = open("hi.txt","w")
b = ["zoro","sasuke","eren","tangiro"]
a.writelines("\n".join(b))
a.close()'''

#file open

'''a = open("error.py")
print(a.read())'''

'''a = open("C:\\Users\\Abcom\\Desktop\\python\\dict.py")
print(a.read())'''


'''import os
print(os.path)
print(os.getcwd())
print(os.chdir(r"C:\Users\Abcom\Desktop\codepy"))
print(os.listdir())
b = open("1.py")
print(b.read())'''




