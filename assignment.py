# TODO 1: Place your docstring here


# TODO 2: Create a constant called SALES_TAX and set it to 0.06


# TODO 3: Get user input asking for the initial price of their item. Save it to a variable named 'initial_price'
# Hint: You may want to convert it to a float, see Module 1 assignment on casting
# eg: 15.99



# TODO 4: create a variable named 'subtotal', assign subtotal the value of initial_price
# eg: 15.99



# TODO 5: get user input on if they have a cash coupon, 'yes' or 'no', assign it to a variable 'ask_cash_coupon'



# TODO 6: Create an if statement
# if ask_cash_coupon is equal to 'yes', then
#      ask user if it is 5 or 10 dollar coupon, assign to variable cash_coupon_amount
# else assume no cash coupon
# either inside or outside of your if statement, then set subtotal equal to subtotal minus cash_coupon_amount
# eg: 15.99(subtotal) - 5.00 (cash coupon) = 10.99




# TODO 7: Similar to TODO 6, do the same thing but for a percent discount coupon
# use ask_discount_coupon and discount_coupon_amount for variable names
# this one you will look for a 10% 15% or 20% coupon, assume these are passed in as '10', '15', or '20'
# then, either inside or outside of your if statement, set subtotal equal to subtotal minus (subtotal times (discount_coupon_amount divided by 100))
# eg: 10.99_subtotal_ - (10.99_subtotal_ * (20 / 100 )) = $8.792
# alternatively you could do subtotal = subtotal * (1 - (discount/100))




# TODO 8: create a variable called tax_amount, set it to subtotal * SALES_TAX
#eg: 8.792 * .06 = $0.52752


# TODO 9: create a variable called shipping_cost and set it to 0.00
# write an if statement of if subtotal is less than $50 then
#     (nested) if subtotal is less than 10, shipping_cost is 5.95
#     (nested) else if subtotal is equal to or above 10$ AND less than $30, shipping_cost is 7.95
#     (nested) else if subtotal is eqal to or above $30 and less than $50, shipping_cost is $11.95
# eg: subtotal of $8.792 would be 5.95 in shipping

# TODO 10: create a variable called total; and set it equal to subtotal + tax_amount + shipping_cost
# eg: subtotal 8.792 + tax 0.52752 + shipping 5.95 = 15.26952

#TODO 11: create print statements that match, and are rounded to 2 decimal places:
# "Subtotal.....${subtotal}"
# "Tax..........${tax_amount}"
# "Shipping.....${shipping_cost}"
# "Total........${total}"

#example:
# "Subtotal.....$8.79"
# "Tax..........$0.53"
# "Shipping.....$5.95"
# "Total........$15.27"


