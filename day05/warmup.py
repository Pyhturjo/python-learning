def greet():
    print("Hello")
    

while True:
    print("1. Say Hello")
    print("2. Quit")
    choose=int(input("Choose:"))
    if choose == 1:
        greet()
    elif choose == 2:
        break
    else:
        print("Wrong Choice")

