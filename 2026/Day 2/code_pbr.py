import pandas as pd

with open("data/day2.txt") as file:
    data = file.readlines()[0].strip()

colours = {'r': 0,
           'o': 1,
           'y': 2,
           'g': 3,
           'b': 4,
           'v': 5
          }

count = 0
prev = count
for letter in data:
  move = (colours[letter] - prev) % 6
  if move == 0 :
     move = 6
  count += move
  prev = colours[letter]
print(f"Part 1:{count}")

colour_order = ['r','v','b','g','y','o']
counts = pd.Series(list(data)).value_counts()
total = 6 #just hardcoded because there's a red
for i, colour in enumerate(colour_order):
    if colour in counts.index:
        total += 6 * (counts[colour] - 1)
        if i < 5:
            d = 1
            while d <= (5 - i):
              if colour_order[i + d] in counts.index:
                total += 6 - d
                break
              d += 1
                  
print(f"Part 2:{total}")