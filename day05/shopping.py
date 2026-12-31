items=[]
for i in range(4):
    name = input("Item:")
    name = name.lower()
    if name in items:
        print("Already in the list")
    else:
        items.append(name)
        print("added")
print(items)
print(f"Foods:{len(items)}")