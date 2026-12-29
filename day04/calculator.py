def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    return a/b

def run_calculator():
    while True:
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Quit")

        choice=int(input("Give your choice: "))
        if choice==5:
            print("Goodbye!")
            break

        a=int(input("A:"))
        b=int(input("B:"))


        if choice==1:
            result=add(a,b)
            print(f"Result: {result}")
        elif choice==2:
            result=subtract(a,b)
            print(f"Result: {result}")
        elif choice==3:
            result=multiply(a,b)
            print(f"Result: {result}")
        elif choice==4:
            if b==0:
                print("Your can not divide by zero")
            else:

                result=divide(a,b)
                print(f"Result: {result}")
        else:
            print("Wrong choice")


run_calculator()