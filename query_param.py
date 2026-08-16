import requests
url="https://jsonplaceholder.typicode.com/posts"
param={
    "userId": 1
}
response= requests.get(url,params=param)
print("Generated URL:", response.url)
print("Status Code:", response.status_code)