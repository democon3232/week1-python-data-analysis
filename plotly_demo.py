import plotly.graph_objects as go
import numpy as np

# Generate random weekly sales data
sales = np.random.randint(100, 1000, size=7)
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

# Create a bar chart
fig = go.Figure(data=[go.Bar(x=days, y=sales, marker_color='blue')])

# Add title and labels
fig.update_layout(
    title="Weekly Sales Data",
    xaxis_title="Days",
    yaxis_title="Sales",
    template="plotly_dark"
)

# Show chart in browser
fig.show()
