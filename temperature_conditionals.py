temperatures = [23, 25, 19, 30, 28, 22, 24]

for i, temp in enumerate(temperatures):
    if temp > 27:
        print(f"Day {i+1}: Hot day")
    elif temp < 20:
        print(f"Day {i+1}: Cool day")
    else:
        print(f"Day {i+1}: Nice day")
