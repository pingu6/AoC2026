from functools import reduce
from pathlib import Path

IDs = Path("input.txt").read_text().splitlines()
sorted_ids = list(int(i) for _, i in sorted([(IDs.count(i), i) for i in set(IDs)]))


print(f"most common: {reduce(lambda x, y: x * y, sorted_ids[-3:])}")
print(f"least common: {reduce(lambda x, y: x * y, sorted_ids[:3])}")
