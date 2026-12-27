total = 0
while True:
    number = int(input("Number:"))
    if number == 0:
        break
    else:
        total+=number
print(f"Total:{total}")