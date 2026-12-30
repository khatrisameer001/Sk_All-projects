import requests 
from bs4 import BeautifulSoup
import pandas as pd

url='https://webscraper.io/test-sites/e-commerce/allinone/computers/tablets'

r=requests.get(url)
print(r.status_code)

soup=BeautifulSoup(r.text,'lxml')
print(soup)

price=soup.find_all('h4',{"class":"price float-end card-title pull-right"}) 
_price=[" ".join(t.text.split()) for t in price]
print(_price)


title=soup.find_all('a',{"class":"title"})
_title=[" ".join(t.text.split()) for t in title]
print(_title)

description=soup.find_all('p',{"class":"description card-text"})
_description=[" ".join(t.text.split()) for t in description]
print(_description)

review=soup.find_all('p',{"class":"review-count float-end"})
_review=[" ".join(t.text.split()) for t in review]
print(_review)

# print(len(_price))
# print(len(_title))
# print(len(_description))
# print(len(_review))

df=pd.DataFrame({"price":_price,
       "title":_title,
       "description":_description,
       "review":_review})

print(df.head())

df.to_csv("tabltes.csv")