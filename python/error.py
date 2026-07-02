'''error handling: 3 types
1. syntax error = compile error 
2. runtime error =during execution time
3. logical error = error in logic cant visible '''

#1
'''for i in range(10)
print(i #no : no  no identation #1'''

#2
'''a = int(input("a"))
b = int(input("b"))
print(a//b)#value error'''

#3
'''a = 10
if a<5:
    print("t")#no op #3'''





#Exception Handling
#try : instruction from which we are expecting the exception '
#except : exception is raised in try block .it will be handle by this block
#else: optional (no - exception)
#finally : always



while True:
    try:
        a = int(input("a"))
        b = int(input("b"))
        c = a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("no exception")
    finally:
        print("prg end...")

        
                
     


