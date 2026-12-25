name=input("Your Name: ")
age=input("Age: ")
age=int(age)
city=input("Your city: ")
goal=input("Your Goal: ")

print("="*30)
print("PROFILE CARD")
print("="*30)
print("Name:", name)
print("Age:", age)
print("City:", city)
print("Goal:", goal)

print("In 5 years I will be ",age+5)
if age>=18:
    print("Status: Adult")
else:
    print("Status: Minor")
print("="*30)