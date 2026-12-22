"""
API = Application Programming Interface
    - APIs are how modern software talks to each other.
    - It is like a waiter at a restaurant. You tell it what you want, and it brings you the data.
    - They’re the bridges that connect your code to other systems.
    - With APIs, you can:
        - Pull customer data from your CRM
        - Get order infomration from Shopify or WooCommerce
        - Send messages through Slack or Email Services
        - Use AI Models from Groq, OpenAI, ...etc.

What is JSON? 
    > JSON (JavaScript Object Notation) is just a way to structure data, similar to CSV or Excel files.
    While CSV stores data in rows and columns, JSON uses key-value pairs like Python dictionaries.

How it works ?
1. Send a request to API's URL with Parameters.
2. API processes your request and finds the data.
3. Receive JSON data back with the information.
4. Extract the specific parts you need.
"""

import requests

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

print(data)
print(type(data))

temperature = data['current']['temperature_2m']
print(f"Current Temperature [Paris] in Celius: {temperature} °C")


def get_weather(latitude, longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"
    response = requests.get(url)
    data = response.json()
    return data['current']['temperature_2m']


# Get temperature for different cities
paris_temp = get_weather(48.85, 2.35)
london_temp = get_weather(51.50, -0.12)
tokyo_temp = get_weather(35.68, 139.69)

print(f"Paris: {paris_temp}°C")
print(f"London: {london_temp}°C")
print(f"Tokyo: {tokyo_temp}°C")
