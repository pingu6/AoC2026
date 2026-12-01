from pathlib import Path
from math import prod

IDs = Path("input.txt").read_text().splitlines()
sorted_ids = list(int(i) for _, i in sorted([(IDs.count(i), i) for i in set(IDs)]))


print(f"most common:  {prod(sorted_ids[-3:])}")
print(f"least common: {prod(sorted_ids[:3])}")
