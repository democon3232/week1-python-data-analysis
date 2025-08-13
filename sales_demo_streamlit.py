import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# --- 1️⃣ NumPy: Create random sales data ---
np.random.seed(42)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
product_a = np.random.randint(100, 200, size=6)
product_b = np.random.randint(80, 150, size=6)

# Print in terminal
print("📊 Sales Data:")
sales_df = pd.DataFrame({"Month": months, "Product A": product_a, "Product B": product_b})
print(sales_df)

# --- 2️⃣ Pandas: Total sales ---
sales_df["Total Sales"] = sales_df["Product A"] + sales_df["Product B"]

# --- 3️⃣ Matplotlib: Plot chart ---
plt.figure(figsize=(8,5))
plt.plot(months, product_a, marker='o', label="Product A")
plt.plot(months, product_b, marker='o', label="Product B")
plt.plot(months, sales_df["Total Sales"], marker='o', label="Total Sales")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.legend()
plt.tight_layout()

# --- Streamlit: Show table and chart in browser ---
st.title("Sales Data Dashboard")
st.write("📊 Sales Data Table")
st.dataframe(sales_df)

st.write("📈 Sales Chart")
st.pyplot(plt)
