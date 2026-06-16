import requests
from bs4 import BeautifulSoup
import json

url = "https://quotes.toscrape.com/"
response = requests.get(url)

soup = BeautifulSoup(response.text,"html.parser")

quotes = soup.find_all("span",class_="text")
authors = soup.find_all("small",class_="author")





data =[]

for quote,author in zip(quotes,authors):
   data.append({"quote":quote.text,
               "author":author.text
   
   })
print(data)


 


i =1
for quote,author in zip(quotes,authors):
   if author.text=="Albert Einstein":
      print("Einstein quotes")
      print(f"{i}.{quote.text}")
      i = i+1


with open("quotes.json","w")as f:
   json.dump(data,f,indent=4)

print("data saved")       
    