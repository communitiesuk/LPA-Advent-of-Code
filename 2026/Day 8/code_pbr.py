from math import ceil

with open("data/day8.txt") as file:
    seed = file.readline().split(" ")[1].strip()
    ps_start = int(file.readline().split(": ")[1].strip())
    ps_len = int(file.readline().split(": ")[1].strip())

def d8_step(input, n):
  return input + input[n-1:n+n-1][::-1]

step = 1
input = seed
while len(input) < ps_start + ps_len:
    input = d8_step(input, step)
    step += 1

print(f"Part 1: {input[ps_start - 1:ps_start - 1 + ps_len]}")

def find_d8_step(pos, offset):
    return ceil(-0.5 + (2 * (pos - offset) + 0.25)**0.5)
def find_d8_step_start(step, offset):
    return int((step - 1) * (step) * 0.5) + offset

start = 100000000000000 + ps_start - 1
offset = len(seed)
out = ""
for i in range(ps_len):
  pos = start + i
  while pos >= offset:
    step = find_d8_step(pos + 1, offset)
    dist_from_end = pos - find_d8_step_start(step, offset) + 1
    pos = 2 * step - 1 - dist_from_end
  out += seed[pos]
print(f"Part 2: {out}")