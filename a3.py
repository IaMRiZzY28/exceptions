valid = False
while not valid:
    try:
        n = int(input("Enter a number: "))
        while n % 2 == 0:
            print("again nub")
            n = int(input("Enter a number: "))
        valid = True
    except ValueError:
        print("wrong brotherr learn english")