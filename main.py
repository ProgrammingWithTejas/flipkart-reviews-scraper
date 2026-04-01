import requests
from bs4 import BeautifulSoup

# 1. Specify the URL of the webpage you want to scrape
# URL = "https://www.amazon.in/s?k=asd" 
URL = input("Please Type the URL of the site to scrape: ")
product = input("Please Type the name of the product to scrape: ")
URL_SEARCH = f"{URL}/s?k={product}"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}
# print(URL)

# 2. Fetch the HTML content using requests
try:
    response = requests.get(URL_SEARCH, headers=headers)
    response.raise_for_status() # Raise an exception for bad status codes (4xx or 5xx)
except requests.exceptions.RequestException as e:
    print(f"Error fetching the URL: {e}")
    exit()
    
html_content = response.content # Use .content to handle character encoding better than .text

# 3. Parse the HTML content with BeautifulSoup
soup = BeautifulSoup(html_content, "html.parser") # 'html.parser' is Python's built-in parser

# 4. Extract specific data
# To get the title tag text
# <a class="a-link-normal s-line-clamp-2 puis-line-clamp-3-for-col-4-and-8 s-link-style a-text-normal" target="_blank"
# title_tag = []
title_tag = soup.find_all('a', class_='a-link-normal s-line-clamp-2 puis-line-clamp-3-for-col-4-and-8 s-link-style a-text-normal', href=True, limit=10) # find() gets the first match
a_tags = []
for tag in title_tag:
    a_tags.append(URL + tag.get('href'))

with open("links.txt",'w') as f:
    f.write("\n".join(a_tags))