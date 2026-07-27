# operater:
# An operation is a symbel that tells python to perform an operation an values or variable 
# example :
a=10
b=5
print(a+b) # your out put is 15 . Heare "+" is a operater

# make a calculator using operater.
print("WELCOME TO MY CALULATOR")
NUM1=float(input("please enter your first number"))
NUM2=float(input(" please enter your secand number"))

print (" choose an operation ")
print("1. Addition(+)")
print("2.Subtraction (-)")
print("3.Multiplucation(*)")
print("4.Division (/)")
print("5.Modulus(%)")
print("6.Exponent (**)")
print("7.Floor division")

choice=input(" Please enter your choice(1-7):")
if choice == "1":
    print("result =", NUM1 + NUM2)
elif choice =="2":
    print("result=",NUM1-NUM2)
elif choice == "3":
    print("result=",NUM1*NUM2)
elif choice=="4":
    if NUM2!=0:
      print("resuly=",NUM1/NUM2)
    else:
        print("ERRER:DIVISION BY ZEERO IS NOT ALLOWED")
elif choice=="5":
    print("result=",NUM1%NUM2)
elif choice=="6":
    print("result=", NUM1**NUM2)
elif choice=="7":
    print("result=",NUM1//NUM2)
else:
    print("invalid choice")