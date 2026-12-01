from collections import Counter
from math import prod


with open("input.text") as file:
    freq = Counter(int(line) for line in file)

by_frequency = sorted(freq, key=lambda x: freq[x], reverse = False)
print(by_frequency[:3])
print(prod(by_frequency[:3]))
