```python
# Create a dictionary where each key represents a guest and each value is another dictionary containing the items they brought
all_guests = {'Alice': {'apples': 5, 'pretzels': 12},
              'Bob': {'ham sandwiches': 3, 'apples': 2},
              'Carol': {'cups': 3, 'apple pies': 1}}

# Function to calculate the total number of a specific item brought by all guests
def total_brought(guests, item):
    # Initialize a variable to store the total number of the item brought
    num_brought = 0
    # Iterate over each guest and their items
    for k, v in guests.items():
        # Add the number of the item brought by the current guest to the total
        num_brought = num_brought + v.get(item, 0)
    # Return the total number of the item brought
    return num_brought

# Print the total number of items being brought
print('Number of things being brought:')
print(' - Apples ' + str(total_brought(all_guests, 'apples')))
print(' - Cups ' + str(total_brought(all_guests, 'cups')))
print(' - Cakes ' + str(total_brought(all_guests, 'cakes')))
print(' - Ham Sandwiches ' + str(total_brought(all_guests, 'ham sandwiches')))
print(' - Apple Pies ' + str(total_brought(all_guests, 'apple pies')))
```