from itertools import product
with open("data/day5.txt") as file:
    day5 = file.readlines()[0].strip().split(' ')

def parsed5(button):
    contents = button[1:-1]
    #I'm sure there's a better way that I should have learned from parsing
    #for compilers
    if contents == 'bksp':
        return lambda x : x // 10
    elif contents == 'oct':
        return lambda x : int(oct(x)[2:])
    elif '->' in contents:
        return lambda x : int(str(x).replace(contents[0], contents[-1]))
    elif '/' in contents:
        return lambda x : x // int(contents[-1])
    elif '*' in contents:
        return lambda x : x * int(contents[-1])
    else:
        return lambda x : x * 10 + int(contents)
        

buttons = [(button, parsed5(button)) for button in day5]

poss_3 = set([0])

for i in range(1,4):
  for comb in product(buttons, repeat=i):
      x = 0
      for button in comb:
          x = button[1](x)
          poss_3.add(x)
print (f"Part 1: {sum(poss_3)}")

poss_all = set([0])

added = set([0])
while len(added) > 0:
    new_added = set()
    for button in buttons:
        for val in added:
            attempt = button[1](val)
            if attempt not in poss_all and attempt < 10000 :
                poss_all.add(attempt)
                new_added.add(attempt)
    added = new_added
print (f"Part 2: {sum(poss_all)}")