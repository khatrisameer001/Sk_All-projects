import requests 
from bs4 import BeautifulSoup
import pandas as pd


url='https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops'

r=requests.get(url)
print(r.status_code)
# print(r.text)
soup=BeautifulSoup(r.text,'lxml')
print(soup)

# ans=soup.find('h4',{"class":'price float-end card-title pull-right'})

# list=[]
# for i in ans:
#     list.append(i.text)

# l=[i.text for i in ans]
# print(l)

price=soup.find_all('h4',{"class":'price float-end card-title pull-right'})
cleaned_price = [" ".join(t.text.split()) for t in price]
print(cleaned_price)

titles = soup.find_all('a', {"class": "title"})
cleaned_titles = [" ".join(t.text.split()) for t in titles]
print(cleaned_titles)

descriptions = soup.find_all('p', {"class": "description card-text"})
cleaned_descriptions = [" ".join(t.text.split()) for t in descriptions]
print(cleaned_descriptions)

review = soup.find_all('p', {"class": "review-count float-end"})
cleaned_review = [" ".join(t.text.split()) for t in review]
print(cleaned_review)

print(len(cleaned_titles))
print(len(cleaned_price))
print(len(cleaned_descriptions))
print(len(cleaned_review))

df = pd.DataFrame({
    "price": cleaned_price,
    "title": cleaned_titles,
    "description": cleaned_descriptions,
    "review": cleaned_review
})

print(df.head())

df.to_csv("laptop.csv")