# ISM2411 - Module 7: Functions
#
# Self-Assessment 1 - The first bug I noticed was the missing colon after "for sale in sales".
# A SyntaxError points to that line, so checking the traceback is a useful first step before looking for mistakes in the calculations.

# Self-Assessment 2: apply_discount(price, tier) takes an original price and a customer tier.
# It chooses the tier's discount rate (gold 15%, silver 10%, bronze 5%, or no discount) and returns the price after that discount.
#  A colleague could use the function by knowing its two inputs and returned value.

# Self-Assessment 3 - AI disclosure:
# ChatGPT assisted with identifying the errors in broken_sales.py, and explaining the functions and scope experiment.
# I should run and review the script myself before submitting it, so that AI helps me understand the work rather than replacing that work.


def calculate_tax(price, rate):
    return price * rate


print(f"Tax on $100 at 7%: ${calculate_tax(100, 0.07):.2f}")
print(f"Tax on $250 at 8%: ${calculate_tax(250, 0.08):.2f}")


# --- Exercise 2 ---

def apply_discount(price, tier):
    if tier == "gold":
        discount = 0.15
    elif tier == "silver":
        discount = 0.10
    elif tier == "bronze":
        discount = 0.05
    else:
        discount = 0

    return price * (1 - discount)


for tier in ["gold", "silver", "bronze", "none"]:
    print(f"{tier + ':':8} ${apply_discount(200, tier):.2f}")


# --- Exercise 3 ---

discounted = apply_discount(200, "gold")
with_tax = discounted + calculate_tax(discounted, 0.07)
print(f"After gold discount: ${discounted:.2f}")
print(f"After tax: ${with_tax:.2f}")


def final_price(price, tier, tax_rate):
    discounted_price = apply_discount(price, tier)
    tax = calculate_tax(discounted_price, tax_rate)
    return discounted_price + tax


print(f'final_price(200, "gold", 0.07) = ${final_price(200, "gold", 0.07):.2f}')


# --- Exercise 4 ---

orders = [(200, "gold"), (150, "silver"), (80, "bronze"), (500, "none")]
for price, tier in orders:
    total = final_price(price, tier, 0.07)
    print(f"Price: ${price} | Tier: {tier} | Final: ${total:.2f}")


# --- Exercise 5 ---
# Fixed version of broken_sales.py:

sales = [120, 80, 250, 175, 90]

total = 0
for sale in sales:
    # Fix 1: add each sale instead of replacing the running total.
    total += sale
print(f"Total: ${total}")

count = 0
# Fix 2: a for statement must end with a colon.
for sale in sales:
    count += 1
print(f"Count: {count}")

i = 0
# Fix 3: the last valid index is len(sales) - 1, so use <, not <=.
while i < len(sales):
    print(sales[i])
    i += 1


# --- Exercise 6 ---

x = 100  # Global variable.


def double_it():
    x = 999  # Local variable that exists only inside this function.
    return x * 2


# Scope: changing a local variable named x does not change the global x.
# The output is 100, then 1998, then 100.
print(x)
print(double_it())
print(x)
