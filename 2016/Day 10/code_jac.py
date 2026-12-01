with open('input_jac.txt') as f:
    data = [d.strip() for d in f.readlines()]
    
from itertools import cycle
data = cycle(data)

bots = {}
outputs = {}

pt1 = ""
comparison = False
while not comparison:
    instruction = next(data)
    words = instruction.split(" ")
    if words[0] == "value":
        bots[int(words[-1])] += "|" + int(words[1])
    else:
        chips = map(bots[int(words[1])].split("|"), int)
        if len(chips) == 2:
            if words[5] == "output" and words[-2] == "output":
                outputs[int(words[6])] = min(chips)
                outputs[int(words[-1])] = max(chips)
            elif words[5] == "output" and words[-2] == "bot":
                outputs[int(words[6])] = min(chips)
                bots[int(words[-1])] = max(chips)
            elif words[5] == "bot" and words[-2] == "output":
                bots[int(words[6])] = min(chips)
                outputs[int(words[-1])] = max(chips)
            elif words[5] == "bot" and words[-2] == "bot":
                bots[int(words[6])] = min(chips)
                bots[int(words[-1])] = max(chips)
    if 61 in chips and 17 in chips:
        pt1 = int(words[-1])
        comparison = True
        
print(pt1)
        