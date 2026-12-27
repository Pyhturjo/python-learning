n=input("How many days:")
n=int(n)
total=0

for i in range(1,n+1):
    spent=input("Spent:")
    spent=int(spent)
    total=total+spent

print("Total Spent:",total)