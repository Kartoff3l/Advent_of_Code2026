import math
from collections import Counter
with open("input.txt", "r", encoding="utf-8") as file:
    numbers = [int(line) for line in file if line.strip()]
counts = Counter(numbers)
desc = sorted(counts, key=counts.get, reverse=True)[:3]
asc = sorted(counts, key=counts.get)[:3]
print(desc)
print(math.prod(desc))
print(asc)
print(math.prod(asc))

