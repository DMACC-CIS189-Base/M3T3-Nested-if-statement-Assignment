# Nested if statement Assignment

M3 Topic 3 Nested if statements assignment

## Instructions for students

- Implement your solutions in `assignment.py`
- The tests in `test_assignment.py` can be inspected but do not modify them

### Directions - Copy/Pasted from Canvas

An online shopping retailer offer two types of discounts, cash-off coupons and percent discount coupons. You must add tax after applying coupons. If you have cash-off coupons, those must be applied first, then apply the percent discount coupons on the pre-tax amount.

The following is the order of calculations: 

1. The first is cash-off coupons. You may apply one $5 or $10 cash off coupon per order.
2. The second is percent discount coupons for 10%, 15%, or 20% off.
3. The third is tax, 6% of the cost after cash-off and percent discount coupons.
4. The fourth is shipping cost (applied to pre-tax amount from step 2):
  * up to $10 dollars, shipping is $5.95
  * $10 and up to $30 dollars, shipping is $7.95
  * $30 and up to $50 dollars, shipping is $11.95
  * Shipping is free for $50 and over

Write a script that prompts the user for the the amount of the original purchase price, the cash coupon and the percent coupon. Then calculate and return the total order price for the item.

For instance, you have $5 off and 30% coupons and the item is $15.99, you will first take:

* $15.99 - $5.00 = $10.99.
* 30% off $10.99 to get $7.69
* Calculate tax at 6% (.06 * 7.69 = 0.46)
* Add shipping cost to pre-tax price (which is $7.69 in this example): $5.95 + $7.69 = $13.64.
* Total cost = 13.64 + .46 = 14.10.

Do not round intermediate values. Your final result should be rounded to 2 decimal places. In order to receive full credit, your code must return the correct final price to 2 decimal places.