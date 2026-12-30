import requests 
from bs4 import BeautifulSoup
import pandas as pd

url='https://www.squareyards.com/sale/independent-houses-for-sale-in-surat'

r=requests.get(url)
print(r.status_code)

soup=BeautifulSoup(r.text,'lxml')
print(soup)

heading=soup.find_all('h2',{"class":"heading"})
print(heading)
l = [i.text for i in heading]
print(l)
# heading=[" ".join(t.text.split()) for t in heading]
# print(heading)

# location=soup.find_all('p',{"class":"location"}) 
# location=[" ".join(t.text.split()) for t in location]
# print(location)

# price=soup.find_all('p',{"class":"listing-price"}) 
# price=[" ".join(t.text.split()) for t in price]
# print(price)

# information=soup.find_all('ul',{"class":"listing-information"}) 
# information=[" ".join(t.text.split()) for t in information]
# print(information)

# description=soup.find_all('div',{"class":"description redirectReadMore"}) 
# description=[" ".join(t.text.split()) for t in description]
# print(description)

# scrollbar=soup.find_all('ul',{"class":"chip-list scrollbar-hide"}) 
# scrollbar=[" ".join(t.text.split()) for t in scrollbar]
# print(scrollbar)

# agent=soup.find_all('strong',{"class":"agent-name"}) 
# agent=[" ".join(t.text.split()) for t in agent]
# print(agent)


print(len(heading))
# print(len(location))
# print(len(price))
# print(len(information))
# print(len(description))
# print(len(scrollbar))
# print(len(agent))

# df = pd.DataFrame({
#     "heading": pd.Series(heading),
    # "location": pd.Series(location),
    # "price": pd.Series(price),
    # "information":pd.Series(information),
    # "description":pd.Series(description),
    # "scrollbar": pd.Series(scrollbar),
    # "agent": pd.Series(agent),

    # })


df=pd.DataFrame({"heading":heading,
#        "location":location,
#        "price":price,
#        "information":information,
#        "description":description,
#         "scrollbar":scrollbar,
#         "agent":agent
    })

print(df.head())

df.to_csv("house square yard.csv")