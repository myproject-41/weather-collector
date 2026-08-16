import requests

# url = "https://randomuser.me/api/t"  # Replace with the actual API endpoint
url1 = "https://randomuser.me/api/"
response = requests.get(url1)
print(f"Status Code: {response.status_code}")
print(f"response: {response.text}")
data = response.json()
print(f"data: {data}")
print(type(data))
print(f"data[results]: {data['results']}")
first_user=data["results"][0]["name"]["first"]
print(f"First User: {first_user}")
City=data["results"][0]["location"]["city"]
print(f"City: {City}")


