import matplotlib.pyplot as plt
import numpy as np


# Generate random sales data for a week
sales = np.random.randint(100, 1000, size=7)
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

# Create a bar chart
plt.bar(days, sales, color='skyblue')
plt.title('Weekly Sales')
plt.xlabel('Days of the Week')
plt.ylabel('Sales')
plt.ylim(0, max(sales) + 100)

# Highlight the day with max sales
max_day_index = np.argmax(sales)
plt.bar(days[max_day_index], sales[max_day_index], color='orange', label='Highest Sales')
plt.legend()

# Show the plot
plt.show()