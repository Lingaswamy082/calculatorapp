while True:
    first_number=float(input("Enter Input First Number: "))
    operator=input("Enter A Operator(+,-,*,/) :")
    second_number=float(input("Enter Input Second Number :"))
    if operator=="+":
        Result=first_number+second_number
        print(Result)
    elif operator=="-":
        Result=first_number-second_number
        print(Result)
    elif operator=="*":
        Result=first_number*second_number
        print(Result)
    elif operator=="/":
        if first_number !=0:
            Result=first_number/second_number
            print(Result)
        else:
            print("Denominator Not Equal To Zero")
    else:
        print("Enter Valid Opeartor")

    choice=input("Enter U want Agian Calculation Then Enter(Y/n):")
    if choice.lower() != "y":
        break