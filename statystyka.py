import re
from collections import Counter

with open("hamlet.txt", "r", encoding="utf-8") as file:
    text = file.read().lower()

words = re.split(r'[\s.,;:!?()\-"\'\[\]]+', text)

word = [w for w in words if w]

counter = Counter(words)

for word, count in counter.most_common(20):
    print(word, count)

    
