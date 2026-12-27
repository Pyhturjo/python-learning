n=input("How many item:")
n=int(n)
total=0

for i in range(1,n+1):
    price=input("What is the price:")
    price=int(price)
    if price>=100:
        total=total+price



print("The total is:",total)