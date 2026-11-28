# Reflection 1:
# I was surprised that Python lists can change size after they are created, and that I can use a negative index to access items from the end.
#  I also learned that slicing lets me select several items without writing a loop.

# Reflection 2:
# At my flight school job, a Python list could help me keep track of daily aircraft bookings or billing amounts.
#  I could calculate totals and find the largest transaction automatically instead of checking each Excel row.


#Exercise 1: Build the list
inventory = ["pen", "notebook", "stapler", "tape", "marker"]

print(inventory)
print(len(inventory))


#Exercise 2: Index practice
print(inventory[0])
print(inventory[-1])
print(inventory[len(inventory) // 2])


#Exercise 3: Slicing
print(inventory[:3])
print(inventory[-2:])
print(inventory[::2])


#Exercise 4: Modify
inventory.append("envelope")
print(inventory)

inventory.remove("tape")
print(inventory)

inventory.sort()
print(inventory)


#Exercise 5: Tuple comparison
coords = (40.7128, -74.0060)

try:
    coords[0] = 99
except TypeError:
    print("TypeError caught: tuples cannot be changed after creation.")
    print("Tuples are useful for coordinates because they keep values fixed.")

print(coords)


#Exercise 6: Average of sales
sales = [100, 250, 75, 480, 200]

total = sum(sales)
count = len(sales)
average = total / count

print(f"Total: {total}")
print(f"Count: {count}")
print(f"Average: {average}")
print(f"Best: {max(sales)}")
print(f"Worst: {min(sales)}")


#Exercise 7: Accumulator pattern
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []

for price in prices:
    discounted.append(round(price * 0.90, 2))

print(f"Original prices: {prices}")
print(f"Discounted prices: {discounted}")


#Exercise 8: Filter above threshold
sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []

for sale in sales:
    if sale > 300:
        high_sales.append(sale)

print(f"High sales: {high_sales}")
print(f"Count: {len(high_sales)}")
print(f"Avg: {sum(high_sales) / len(high_sales):.2f}")
