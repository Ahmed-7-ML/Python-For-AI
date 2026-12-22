"""
- Analyze and Visualize data from APIs
- Get weather data for the past 7-days.
    - Analyze, Visualize and Save it.
- `pip install requests pandas matplotlib`

What you’ve accomplished:
    - Connected to real API
    - Worked with dates and time
    - Processed data with pandas
    - Created a visualization
    - Handled files and folders
    - Saved your results

"""

# * Get 7 days of weather -> The Open-Meteo API can give us historical data
import requests
from datetime import datetime, timedelta

# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# Get paris weather for past week
latitude = 30.044420
longitude = 31.235712
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"


# GET Request
response = requests.get(url=url)
data = response.json()

print(data)

# * Load data in pandas DataFrame
import pandas as pd

# Extract the daily data
daily_data = data['daily']

df = pd.DataFrame({
    'date': daily_data['time'],
    'max_temp': daily_data['temperature_2m_max'],
    'min_temp': daily_data['temperature_2m_min']
})

# Check datatypes of DataFrame Columns
df.dtypes

# Display metadata
df.info()

# Calculate the Average
df['avg_temp'] = (df['max_temp'] + df['min_temp']) / 2

# Convert date strings to datetime
df['date'] = pd.to_datetime(df['date'])

# * Visualize data
import matplotlib.pyplot as plt
import os

if not os.path.exists('python-for-ai/assets'):
    os.makedirs('python-for-ai/assets')

# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['max_temp'], 'r-o', label='Max')
plt.plot(df['date'], df['min_temp'], 'b-o', label='Min')
plt.plot(df['date'], df['avg_temp'], 'g--', label='Average')

# Add labels and titles
plt.xlabel("Date")
plt.ylabel('Temperature (°C)')
plt.title('Paris Weather - Past 7 Days')
plt.legend()
plt.grid(True, alpha=0.3)

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the Chart
plt.savefig('python-for-ai/assets/weather_chart.png')
print(f"Average temperature: {df['avg_temp'].mean():.1f}°C")
print("Chart saved to python-for-ai/assets/weather_chart")

plt.show()

# * Save the DataFrame to CSV File
# Create data folder if it doesnot exist
if not os.path.exists('python-for-ai/data'):
    os.makedirs('python-for-ai/data')

# Save to CSV
df.to_csv('python-for-ai/data/paris_weather.csv', index=False)
print("Data saved to data/paris_weather.csv")
