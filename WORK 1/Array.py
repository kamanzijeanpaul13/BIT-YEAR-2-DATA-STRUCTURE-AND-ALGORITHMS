import array

# --- Integers: Generate some item values (could represent worth or count of found items) ---
item_values = [120, 80, 50, 200, 150]

# Compute total, average, minimum, and maximum
total_value = sum(item_values)
average_value = total_value / len(item_values)
min_value = min(item_values)
max_value = max(item_values)

# --- Strings: Create formatted string report using f-strings ---
report = (
    f"Lost-and-Found Registry Summary:\n"
    f"Total Value of Items: ${total_value}\n"
    f"Average Item Value: ${average_value:.2f}\n"
    f"Minimum Value: ${min_value}\n"
    f"Maximum Value: ${max_value}\n"
)
print(report)

# --- Booleans: Apply threshold logic ---
threshold = 100
status = (
    "Above Standard"
    if average_value > threshold and total_value > 300
    else "Below Standard"
)
print(f"Status based on average and total: {status}\n")

# --- Lists: Maintain and modify list of item names ---
item_list = ["Wallet", "Keys", "Phone", "Watch", "Backpack"]
print("Original Item List:", item_list)

# Add new element
item_list.append("Sunglasses")

# Remove item if it matches a condition
item_list = [item for item in item_list if item != "Phone"]

# Sort and display
item_list.sort()
print("Modified Item List (Sorted):", item_list)
print()

# --- Arrays: Use array module for a subset of item values ---
subset_array = array.array('i', [80, 120, 150])
array_sum = sum(subset_array)
print("Array Sum:", array_sum)
print("Compare with item_values subset sum:", sum(item_values[:3]))
print()

# --- Dictionaries: List of item records ---
registry = [
    {"id": 1, "name": "Wallet", "value": 120},
    {"id": 2, "name": "Keys", "value": 80},
    {"id": 3, "name": "Phone", "value": 50},
]

# Update one record (e.g., change value of item with id=2)
for record in registry:
    if record["id"] == 2:
        record["value"] = 100  # new value

# Delete another (e.g., remove item with id=3)
registry = [r for r in registry if r["id"] != 3]

# Compute total value from remaining records
total_dict_value = sum(record["value"] for record in registry)

print("Updated Registry:")
for r in registry:
    print(r)
print(f"\nTotal Value in Registry after updates: ${total_dict_value}")