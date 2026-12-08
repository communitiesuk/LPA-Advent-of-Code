with open("data/day4.txt") as file:
    day4 = [list(line.strip()) for line in file]

def min_instr(code):
    filled = [(i + 1, j) for (i, j) in enumerate(code) if j != '?']
    # Maybe there's a better way to do this? This is very slow
    #print(max(1,len(set(f[1] for f in filled))))
    for m in range(max(1,len(set(f[1] for f in filled))),len(code) + 1):
        done = True
        instr_list = {}
        for f in filled:
          #print(f"f:{f[0] % m}" )
          if (f[0] % m) not in instr_list:
              instr_list[f[0] % m] = f[1]
          elif instr_list[f[0] % m] != f[1]:
              done = False
              break
        if done:
            return m
    return "default"

print(f"Part 1: {sum(min_instr(code) for code in day4)}")
print(f"Part 2: {min_instr([item for sublist in day4 for item in sublist])}")