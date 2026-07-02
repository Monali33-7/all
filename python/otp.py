#otp authentication

import random
import math
import smtplib #simple mail transfer protocal
digits = "0123456789"
OTP = ""
for i in range(6):
    OTP += digits[math.floor(random.random()*10)]
otp = OTP+ " is the otp"
msg = otp
s = smtplib.SMTP("smtp.gmail.com",587)
s.starttls()
s.login("tanmaimonali8@gmail.com","rsie rwvn nlrn zobc")
user = "tanmaimonali8@gmail.com"
email = input("enter your gmail to get otp\n")
s.sendmail(user,email,msg)
while True:
    a = input("enter the otp")
    if a == OTP:
        print("otp verified")
    else:
        print("incorrect")
        
