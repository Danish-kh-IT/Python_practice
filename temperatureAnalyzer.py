# Given data
temperatures = [32, 35, 31, 29, 30, 36, 33, 34, 32, 28]

# Function to calculate average temperature
def average_temp(temps):
    return sum(temps) / len(temps)

# Function to find highest temperature
def highest_temp(temps):
    return max(temps)

# Function to find lowest temperature
def lowest_temp(temps):
    return min(temps)

# Function to count hot days (> 35°C)
def hot_days(temps):
    return len([t for t in temps if t > 35])  #list comprehension using here 

# Function to find normal range days (30–34)
def normal_days(temps):
    return [t for t in temps if 30 <= t <= 34]  #list comprehension using here 

# --- Display Results ---
print("Weather Data Analysis")
print("-" * 30)
print("Temperatures (10 days):", temperatures)
print("Average Temperature:", round(average_temp(temperatures), 2), "°C")
print("Highest Temperature:", highest_temp(temperatures), "°C")
print("Lowest Temperature:", lowest_temp(temperatures), "°C")
print("Number of Hot Days (>35°C):", hot_days(temperatures))
print("Normal Range Days (30–34°C):", normal_days(temperatures))
