from bs4 import BeautifulSoup
import requests, json
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
data = response.json()

if response.status_code == 200:
    for user in data:
        print("Name:", user["name"])
        print("Email:", user["email"])
        print("phone:", user["phone"])
    
    with open("users.json", "w") as f:
        json.dump(data, f, indent=4)
else:
    print("Failed to retrieve data. Status code:", response.status_code)