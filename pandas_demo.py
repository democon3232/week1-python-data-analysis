import pandas as pd
import numpy as np

sales = np.random.randint(100, 1000, size=7)
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']


# Create a DataFrame
df = pd.DataFrame({'Day': days, 'Sales': sales})



# Add total, average, max, min
total_sales = df['Sales'].sum()
average_sales = df['Sales'].mean()
max_sales = df['Sales'].max()
min_sales = df['Sales'].min()
best_day = df.loc[df['Sales'].idxmax(), 'Day']
worst_day = df.loc[df['Sales'].idxmin(), 'Day']



# Print results
print("Sales Data for the Week:\n", df)
print(f"\nTotal Sales: {total_sales}")
print(f"Average Sales: {average_sales}")
print(f"Maximum Sales: {max_sales} on {best_day}")
print(f"Minimum Sales: {min_sales} on {worst_day}")