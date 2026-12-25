name=input("What is your name: ")
age=input("What is you age: ")
age=int(age)

if age<0:
    group=("Invalid age")
elif age<=12:
    group=("Child")
elif age<=17:
    group=("Teenager")
elif age<=59:
    group=("Adult")
else:
    group=("Senior")


print(name)
print(age)
print(name,"your are in this group:",group)