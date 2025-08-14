import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1️⃣ Generate random sales data for a week
sales = np.random.randint(100, 1000, size=7)
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

# 2️⃣ Create a Pandas DataFrame
df = pd.DataFrame({
    'Day': days,
    'Sales': sales
})

# 3️⃣ Data Analysis
total_sales = df['Sales'].sum()
average_sales = df['Sales'].mean()
max_sales = df['Sales'].max()
min_sales = df['Sales'].min()
max_day = df['Sales'].idxmax()  # index of day with max sales

# Print analysis
print("Sales data for the week:", df['Sales'].tolist())
print("Total sales:", total_sales)
print("Average sales:", average_sales)
print("Maximum sales in a day:", max_sales)
print("Minimum sales in a day:", min_sales)
print(f"Day with highest sales: {df.loc[max_day, 'Day']}")

# 4️⃣ Visualization
plt.bar(df['Day'], df['Sales'], color='skyblue')
plt.title('Weekly Sales')
plt.xlabel('Days of the Week')
plt.ylabel('Sales')
plt.ylim(0, max_sales + 100)
plt.bar(df.loc[max_day, 'Day'], max_sales, color='orange', label='Highest Sales')
plt.legend()
plt.show()
