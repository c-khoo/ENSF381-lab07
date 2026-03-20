import requests 
from bs4 import BeautifulSoup 
url = "https://en.wikipedia.org/wiki/University_of_Calgary"
headers = { "User-Agent": "lab07-web-analyzer" } 
try: 
    response = requests.get(url, headers=headers) 
    response.raise_for_status() # Ensures the request was successful 
    soup = BeautifulSoup(response.text, 'html.parser') 
    print(f"Successfully fetched content from {url}") 
except Exception as e: 
    print(f"Error fetching content: {e}")
print(soup.prettify())
#3
headings = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
n_headings = len(headings)
print(f"n headings = {n_headings}")
links = soup.find_all(['a'])
n_links = len(links)
print(f"n links = {n_links}")
paragraphs = soup.find_all(['p'])
n_paragraphs = len(paragraphs)
print(f"n paragraphs = {n_paragraphs}")
#4
import itertools
txt = soup.get_text().lower()
import re 
words = re.findall(r'\b\w+\b', txt)
word_dictionary = dict()
for el in words:
    if el not in word_dictionary.keys():
        word_dictionary[el] = 1
    else:
        word_dictionary[el] += 1
ordered = {k: v for k, v in sorted(word_dictionary.items(), reverse = True, key=lambda item: item[1])}
top5 = dict(itertools.islice(ordered.items(), 5))
print("the most popular words:")
print(top5)


#5
txt_to_find = input("Text to find: ")
count_words = 0

for el in words:
    if el == txt_to_find:
        count_words += 1
print(f"Text \"{txt_to_find}\" was found {count_words} times on the page")
#6
max_len = 0
for p in paragraphs:
    max_len = max(len(re.findall(r'\b\w+\b', p.get_text())), max_len)
if max_len < 5:
    print(f"the biggest paragraph is {max_len} words long, which is lower than the required threshold of 5 words")
else:
    print(f"The biggest paragraph has {max_len} words")


#7
import matplotlib.pyplot as plt 
labels = ['Headings', 'Links', 'Paragraphs'] 
values = [n_headings, n_links, n_paragraphs] 
plt.bar(labels, values) 
plt.title('Group# 8') 
plt.ylabel('Count') 
plt.savefig('web_analysis_results.png') # Save the figure as an image file 
plt.show()