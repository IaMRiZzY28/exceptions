try:
    number = int(input("Enter a number: "))
    print("the number enterwd is",number)
except ValueError as ex:
    print("exception",ex)