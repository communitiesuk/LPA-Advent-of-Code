import pandas as pd
from functools import reduce
import operator

with open("data/day1.txt") as file:
    data = pd.Series([int(line.strip()) for line in file])

counts = data.value_counts()
print(f"Part 1: {reduce(operator.mul, counts.index[:3])}")
print(f"Part 2: {reduce(operator.mul, counts.index[-3:])}")