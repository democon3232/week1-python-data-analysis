# numpy_demo.py
# Week 1 – Python Data Analysis
# Demonstrating basic NumPy operations with random sales data

import numpy as np  # Import NumPy library

# 1️⃣ Create random sales data for a week (7 days)
sales = np.random.randint(100, 1000, size=7)  # Random integers between 100 and 999
print("Sales data for the week:", sales)

# 2️⃣ Total sales for the week
total_sales = sales.sum()
print("Total sales:", total_sales)

# 3️⃣ Average sales
average_sales = sales.mean()
print("Average sales:", average_sales)

# 4️⃣ Maximum and minimum sales
max_sales = sales.max()
min_sales = sales.min()
print("Maximum sales in a day:", max_sales)
print("Minimum sales in a day:", min_sales)

# 5️⃣ Optional: Day with highest sales
day_max = np.argmax(sales)  # Index of maximum sales
print("Day with highest sales (0=Mon, 6=Sun):", day_max)
