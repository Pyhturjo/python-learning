items = ["fish", "egg", "chicken", "mutton", "vegetable", "apple"]
name = input("What item:")
name=name.lower()

if name in items:
    print("Already in the list")
else:
    items.append(name)
    print("Added")
    
print(items)