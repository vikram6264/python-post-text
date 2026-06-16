import requests
import json

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)


if response.status_code == 200:

    users = response.json()

   

    print("User Details\n")

    for user in users:
        print("Name :", user["name"])
        print("Email:", user["email"])
        print("Phone:", user["phone"])
        print()

else:
    print("API request failed")

