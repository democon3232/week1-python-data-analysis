import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

# 1️⃣ NumPy → Create random sales data
np.random.seed(42)  # for repeatable results
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales_a = np.random.randint(100, 200, size=6)  # Product A sales
sales_b = np.random.randint(80, 150, size=6)   # Product B sales

# 2️⃣ Pandas → Organize into a DataFrame
df = pd.DataFrame({
    'Month': months,
    'Product A': sales_a,
    'Product B': sales_b
})

print("📊 Sales Data:")
print(df)

# 3️⃣ Pandas → Calculate total sales
df['Total Sales'] = df['Product A'] + df['Product B']

# 4️⃣ Matplotlib → Plot the data
plt.plot(df['Month'], df['Product A'], marker='o', label='Product A')
plt.plot(df['Month'], df['Product B'], marker='o', label='Product B')
plt.plot(df['Month'], df['Total Sales'], marker='o', label='Total Sales', linewidth=2)

plt.title('Monthly Sales Overview')
plt.xlabel('Month')
plt.ylabel('Units Sold')
plt.legend()
plt.grid(True)
plt.tight_layout()

# Ensure output folder exists
os.makedirs('output', exist_ok=True)
plt.savefig('output/sales_plot.png')  # Save plot
plt.show()
