import requests
from bs4 import BeautifulSoup
import re
import matplotlib.pyplot as plt

url = "https://en.wikipedia.org/wiki/University_of_Calgary"

headers = {
    "User-Agent": "lab07-web-analyzer"
}

soup = None

try:
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')
    print(f"Successfully fetched content from {url}\n")
except Exception as e:
    print(f"Error fetching content: {e}")

# print(soup.prettify())

num_headings = 0

for i in range(1, 7):
    result = soup.find_all(f"h{i}")
    num_headings += len(result)
    # print(f"Number of <h{i}> tags: {len(result)}")

num_links = len(soup.find_all("a"))
num_paragraphs = len(soup.find_all("p"))

print(f"Number of heading tags: {num_headings}")
print(f"Number of links: {num_links}")
print(f"Number of paragraphs: {num_paragraphs}")

# Part 4

text = soup.get_text()
text = text.lower()

words = re.findall(r'\b\w+\b', text)
word_freq = {}      # dictionary to store frequency of each word

for i in range(len(words)):
    existing_keys = word_freq.keys()
    curr_key = words[i]

    if curr_key in existing_keys:
        word_freq[curr_key] += 1
    else:
        word_freq[curr_key] = 1

# sort by frequency
word_freq = sorted(word_freq.items(), key=lambda x:x[1])

print("\nTop 5 most frequent words:")
for i in range(-1, -6, -1):
    word, freq = word_freq[i]
    print(f"\t'{word}': {freq}")

# Part 5

keyword = input("Enter a keyword to search for: ")

text = soup.get_text()
text = text.lower()
words = re.findall(r'\b\w+\b', text)

freq_count = 0
for i in range(len(words)):
    if keyword == words[i]:
        freq_count += 1

print(f"\nCount for keyword '{keyword}' was: {freq_count}\n")

# Part 6

paragraphs = soup.find_all("p")

longest = ""
max_words = 0

for p in paragraphs:
    content = p.get_text()
    content_count = len(re.findall(r'\b\w+\b', content))
    
    if content_count > max_words and content_count >= 5:
        max_words = content_count
        longest = content

print(f"Longest paragraph has {max_words} words: \n{longest}")

# Part 7

labels = ['Headings', 'Links', 'Paragraphs'] 
values = [num_headings, num_links, num_paragraphs] 
plt.bar(labels, values) 
plt.title('Group #8') 
plt.ylabel('Count') 
#plt.savefig('web_analysis_results.png')  # Save the figure as an image file 
plt.show() 