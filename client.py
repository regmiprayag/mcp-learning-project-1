# import requests

# url = "http://127.0.0.1:8000/calculate"
# data = {"x": 1, "y": 2}

# response = requests.post(url, json=data)

# print("Status code:", response.status_code)
# print("Response JSON:", response.json())

from mcp import Client

# Connect to your running MCP server
client = Client("http://127.0.0.1:8000")  # If you’re using SSE mode

# Call the get_data tool
response = client.call_tool("get_data", {"query": "SELECT * FROM users"})
print("Response from MCP:", response)
