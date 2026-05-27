#Multiple_Exceptions
try:
    num1 , num2 = eval(input("Enter two numbers, separated by a comma:"))
    r = num1/num2
    print("Result is", r)

except ZeroDivisionError:
    print("2nd Number is 0 so cannot divide")

except SyntaxError:
    print("Please separate the two numbers with a comma")

except:
    print("Wrong input")

else:
    print("No exceptions")

finally:
    print("This will execute no matter what")
