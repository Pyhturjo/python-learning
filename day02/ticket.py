age = input("what is your age:")
age = int(age)
if age < 5:
    print("Your ticket is free")
elif age <= 17:
    print("Your ticket costs 100 taka")
else:
    print("Your ticket costs 200 taka")