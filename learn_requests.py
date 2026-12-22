"""
* `requests` library is one of the most popular libraries for sending HTTP requests and communicating with APIs and web servers.

1. What is the requests library?
    Imagine that you have a Python application and you want to get information from a website or communicate with an external API.

    For example:
        - Get weather information from a weather API.
        - Send data to a FastAPI backend.
        - Get a response from an LLM API.
        - Download a file from a URL.
        - Authenticate with an external service.

In simple words:
> requests allows Python to communicate with other applications over HTTP/HTTPS.

2. HTTP Methods
    GET    : Retrieve data
    POST   : Send new data
    PUT    : Update existing data
    PATCH  : Partially update data
    DELETE : Delete data

3. Query Parameters:
> Sometimes APIs require additional parameters in the URL.
```
    params = {"userId": 1}
    response = requests.get(url, params=params)
```

4. Headers: 
> Provide additional information about your request
```
    headers = {
        "Authorization": "Bearer YOUR_API_KEY",
        "Content-Type": "application/json"
    }
    response = requests.get(url, headers=headers)
    * Never hardcode real API keys in public repositories. Use environment variables.
```

5. Timeout
> Sometimes a server takes too long to respond.
> You can prevent your application from waiting indefinitely by setting a timeout.
```
    response = requests.get(url, timeout=10) # 10-sec timeout
```
"""

import requests

# ----------------------------------------------------------------------------------------------------------------

# * GET Request: retrieve information from an API.
url = "https://api.github.com/events"
response = requests.get(url)

'''
1. requests.get(url) sends an HTTP GET request.
2. The server processes your request.
3. The server sends a response.
4. Python stores that response in the response variable.
'''

print(response)

print(response.status_code)  # HTTP status code
print(response.text)         # Response as text
print(response.json())       # Response as Python dictionary/list
print(response.headers)      # Response headers
print(response.url)          # Requested URL

# List of Dictionary
print(len(response.json()))

# Exract the Keys of First Dictionary in the List
response.json()[0].keys()  # dict_keys(['id', 'type', 'actor', 'repo', 'payload', 'public', 'created_at'])

data = response.json()
type(data) # list

# ----------------------------------------------------------------------------------------------------------------

# * POST Request: send data to an API, commonly to create new resource.

data = {
    "title": "Learning Python Requests",
    "body": "Learning how to communicate with APIs",
    "userId": 1
}

response = requests.post(url, json=data)

'''
The json parameter automatically:
    - Converts your Python dictionary into JSON.
    - Sets the appropriate Content-Type header.
'''

print(response.status_code)  # HTTP status code
print(response.text)         # Response as text
print(response.json())       # Response as Python dictionary/list
print(response.headers)      # Response headers
print(response.url)          # Requested URL

# ----------------------------------------------------------------------------------------------------------------

# * PUT Request: update an existing resource.


url = "https://jsonplaceholder.typicode.com/posts/1"

data = {
    "id": 1,
    "title": "Updated Title",
    "body": "Updated content",
    "userId": 1
}

response = requests.put(url, json=data)

print(response.status_code)
print(response.json())

# ----------------------------------------------------------------------------------------------------------------

# * PATCH Request: update only specific fields.

url = "https://jsonplaceholder.typicode.com/posts/1"

data = {
    "title": "New Title"
}

response = requests.patch(url, json=data)

print(response.json())

# ----------------------------------------------------------------------------------------------------------------

# * DELETE Request: delete a resource.

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.delete(url)

print(response.status_code)

# ----------------------------------------------------------------------------------------------------------------

# * request with an Error Handling
try:
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)

    # raise_for_status() raises an exception when the server returns an HTTP error status (4xx or 5xx).
    response.raise_for_status()

    data = response.json()
    print(data)

except requests.exceptions.Timeout:
    print("The request timed out!")

except requests.exceptions.ConnectionError:
    print("Unable to connect to the server!")

except requests.exceptions.HTTPError as error:
    print(f"HTTP Error: {error}")

except requests.exceptions.RequestException as error:
    print(f"Request Error: {error}")

# ----------------------------------------------------------------------------------------------------------------

# * Communicate with an LLM API (GROQ)

# Send HTTP requests to Groq Provider
import requests

# To access Environment Variables
import os

# Store your API-Key securely in an `.env` file.
from dotenv import load_dotenv

# Load Environment Variables
load_dotenv(".env")

# Get an API Key
api_key = os.getenv("GROQ_API_KEY")

# Groq API Endpoint
url = 'https://api.groq.com/openai/v1/chat/completions'

# Request Headers
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

prompt = "Compare Fine-Tuning and RAG"

# Request Payload
payload = {
    "model": "openai/gpt-oss-20b",
    "messages": [
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        },
        {
            "role": "user",
            "content": prompt
        }
    ],
    "temperature": 0.7,
    "max_tokens": 1024
}

try:
    # Send POST Request
    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=30
    )
    
    # Raise an Exception for an HTTP Errors
    response.raise_for_status()
    
    # Parse JSON Response
    result = response.json()
    
    # Extract LLM Response
    answer = result['choices'][0]['message']['content']
    
    print(f"Groq Response:\n{answer}")
    
    print("-" * 50)
    usage = result["usage"]
    
    print("Prompt tokens:", usage["prompt_tokens"])
    print("Completion tokens:", usage["completion_tokens"])
    print("Total tokens:", usage["total_tokens"])
except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")
    print(response.text)

except requests.exceptions.Timeout:
    print("Request timed out!")

except requests.exceptions.ConnectionError:
    print("Connection error!")

except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
