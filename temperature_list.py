# List of daily temperatures
temperatures = [23, 25, 19, 30, 28, 22, 24]

# Print each temperature with day
for i, temp in enumerate(temperatures):
    print(f"Day {i+1}: Temp {temp}°C")

# Calculate average temperature
average_temp = sum(temperatures) / len(temperatures)
print(f"\nAverage temperature: {average_temp:.2f}°C")
