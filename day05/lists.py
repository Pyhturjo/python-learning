# foods = ["rice", "fish", "mango", "egg"]
# foods.append("strawberry")

# print(f"I have {len(foods)} foods")
# foods.append("bread")
# print(f"I have {len(foods)} foods")


# colors=["red","blue","green"]
# for colors in colors:
#     print(colors)

# foods=["rice","fish","mango","egg","strawberry","bread"]
# for food in foods:
#     print(f"i like {food}")
# print(food)
# print(foods)


# color=["red","blue"]

# print("green" in color)
# print("red" in color)


# if "yellow" in color:
#     print("found")
# else:
#     print("not found")

items=["fish","egg","chicken","mutton","vegetable","apple"]
food=input("Which food:")

food=food.lower()
if food in items:
    print("Yes, we have it")
else:
    print("Sorry, we don't have it")
