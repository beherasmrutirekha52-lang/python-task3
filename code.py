import requests

url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)
data = response.json()

for i in range(3):
    print(f"Post {i+1}:")
    print(f" ID: {data[i]['id']}")
    print(f" Title: {data[i]['title']}")
    print(f" Body: {data[i]['body'][:50]}...")
    print()