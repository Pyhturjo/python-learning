prices = [120, 45, 300, 80, 150]
expensive = []


for price in prices:
    if price>100:
        expensive.append(price)

print(f"Expensive: {expensive}")
print(f"Count: {len(expensive)}")   