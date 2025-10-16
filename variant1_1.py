item_name1 = input("Enter the first item's name:\n")
price_item1 = float(input("Enter the price of the first item:\n"))
quantity_item1 = int(input("How many of this item are you buying?\n"))

item_name2 = input("Enter the second item's name:\n")
price_item2 = float(input("Enter the price of the second item:\n"))
quantity_item2 = int(input("How many of this item are you buying?\n"))

item_name3 = input("Enter the third item's name:\n")
price_item3 = float(input("Enter the price of the third item:\n"))
quantity_item3 = int(input("How many of this item are you buying?\n"))
total_items = quantity_item1 + quantity_item2 + quantity_item3
before_discounts = price_item1 * quantity_item1 + price_item2 * quantity_item2 + price_item3 * quantity_item3

name = input("What's your name?\n")
is_member = input("Are you a member? (yes/no)\n")
total_previous_purchases = float(input("What was the total amount of your previous purchases?\n"))

member_discount = 10 if is_member == 'yes' else 0
bulk_discount = 5 if total_items > 5 else 0
loyalty_discount = 3 if total_previous_purchases >= 1000000 else 0


total_discount = member_discount + bulk_discount + loyalty_discount
#after_discount = before_discounts * (1 - total_discount/100)

# after_discount1 = before_discounts*member_discount/100
# after_discount2 = before_discounts*bulk_discount/100
# after_discount3 = before_discounts*loyalty_discount/100

after_discount = before_discounts*(1-member_discount/100)
member_discount_amount = before_discounts - after_discount 
after_discount = after_discount*(1-bulk_discount/100)
bulk_discount_amount = before_discounts - after_discount - member_discount_amount
after_discount = after_discount*(1-loyalty_discount/100)
loyalty_discount_amount = before_discounts - after_discount - member_discount_amount - bulk_discount_amount
total_discount_amount = before_discounts - after_discount


tax_rate = 0.12
after_tax_amount = after_discount * (1 + tax_rate)
shipping = 0 if before_discounts > 500000 else 25000
after_shipping = after_tax_amount + shipping

print("\n\n")

print(f"Name:            {name}     Membership status: {is_member}")
print(f"Item 1:          {item_name1},   {quantity_item1} piece(s)")
print(f"Price of item 1: {price_item1:.2f} UZS for each, {quantity_item1*price_item1:.2f} UZS in total")
print(f"Item 2:          {item_name2},   {quantity_item2} piece(s)")
print(f"Price of item 2: {price_item2:.2f} UZS for each, {quantity_item2*price_item2:.2f} UZS in total")
print(f"Item 3:          {item_name3},   {quantity_item3} piece(s)")
print(f"Price of item 3: {price_item3:.2f} UZS for each, {quantity_item3*price_item3:.2f} UZS in total")
print(f"\nSubtotal amount before discounts:    {before_discounts:.2f} UZS")

  
print(f"Member discount eligibility:         {"True" if is_member == 'yes' else "False"}")
print(f"Member discount amount:              {member_discount_amount:.2f} UZS")
print(f"Bulk discount eligibility:           {"True" if total_items > 5 else "False"} ") 
print(f"Bulk discount amount:                {bulk_discount_amount:.2f} UZS")
print(f"Loyalty discount eligibility:        {"True" if total_previous_purchases >= 1000000 else "False"} ")
print(f"Loyalty discount amount:             {loyalty_discount_amount:.2f} UZS")
print(f"Total discounts applied:             {total_discount_amount:.2f} UZS")
print(f"Subtotal after discounts:            {after_discount:.2f} UZS ")
print(f"Tax amount:                          {after_discount * tax_rate:.2f} UZS")
print(f"Free shipping status:                {"True" if shipping == 0 else "False"}")
print(f"Shipping cost:                       {shipping:.2f} UZS")
print(f"Final total:                         {after_shipping:.2f} UZS")
total_amount_saved = total_discount_amount + (25000 - shipping)
print(f"Total amount saved:                  {total_amount_saved:.2f} UZS\n\n")
