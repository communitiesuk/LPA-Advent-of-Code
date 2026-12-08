from functools import cache
from collections import defaultdict

def mentions(desc):
    parts = desc.split(" ")
    out = [part for part in parts if part.lower() != part]
    return out

instructions = defaultdict(list)

with open("data/day7.txt") as file:
    day7 = [line.strip().split(" is ") for line in file]
for line in day7:
    instructions[line[0]].append(line[1])

mentioned = defaultdict(list)
for instr in instructions:
    for i in instructions[instr]:
      for m in mentions(i):
          mentioned[m].append(instr)


values = {}

@cache
def get_value(instr):
    if instr in instructions:
      inst = instructions[instr][0].split(" ")
      if inst[0] == 'at':
          return([int(x) for x in inst[1].split(",")])
      elif inst[1] == 'from':
          vec = (int(x) for x in inst[0].split(","))
          val = get_value(inst[2])
          return([x + y for x, y in zip(vec, val)])
      elif inst[0] == 'between':
          val1 = get_value(inst[1])
          val2 = get_value(inst[3])
          return([(x + y)/2 for x, y in zip(val1, val2)])
    else: return -1


print(f"Part 1: {get_value('SHOVEL')}")
