while True:
    try:
        n1=int(input("Enter number 1: "))
        n2=int(input("Enter number 2: "))

        ch=input("Enter operation (+, -, *, /): ")
        if ch == '+':
            print("Sum:", n1+n2)
        elif ch == '-':
            print("Difference:", n1-n2)
        elif ch == '*':
            print("Product:", n1*n2)
        elif ch == '/':
            print("Quotient:", n1/n2)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")

