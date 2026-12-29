# # def get_total(price,quantity):
# #     return price*quantity

# # rice_total=get_total(80,3)
# # milk_total=get_total(90,2)
# # total=rice_total+milk_total
# # print(f"Total bill:{total}")


# def get_final_price(price,quantity):
    
#     if  price*quantity>=1000:
#         return (price*quantity)*discount
#     return price*quantity

# discount=float(.90)
# print(get_final_price(80, 3))
# print(get_final_price(400, 3))
# print(get_final_price(500, 2))


def get_total(price, quantity):
    print(price * quantity)

bill = get_total(50, 2)
print(bill)