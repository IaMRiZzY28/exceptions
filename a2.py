try:
    num1=int(input("Enter a number 1: "))
    num2=int(input("Enter a number 2: "))
    result = num1/num2
    print("the result is",result)
except ZeroDivisionError:
    print("division by zero is not allowed")
except ValueError:
    print("please enter valid number")
except:
    print("wrongg")
else:
    print("no exception")
finally:
    print("a perfect one my guy go to schoooool")