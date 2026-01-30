print("Simple Calculator")
print("choose an operation:")
print("1.Add")
print("2.subtract")
print("3.Multiply")
print("4.Divide")
choice=input("Enter choice(1/2/3/4):")
Num1=float(input("Enter First Number:"))
Num2=float(input("Enter Second Number:"))
if(choice=="1"):
    print("Result:",Num1+Num2)
elif(choice=="2"):
    print("Result:",Num1-Num2)
elif(choice=="3"):
    print("Result:",Num1*Num2)
elif(choice=="4"):
    if(Num2!=0):
        print("Result:",Num1/Num2)
    else:
        print("Error:Cannot Divide By Zero")
else:
    print("Invalid Choice")