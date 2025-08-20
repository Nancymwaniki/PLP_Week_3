def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    return price
price = int(input("Input the original price: "))
discount_percent = int(input("Input the discount percent: "))

print(calculate_discount(price, discount_percent))