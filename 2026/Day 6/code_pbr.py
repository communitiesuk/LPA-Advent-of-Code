from math import acos, cos, sin
nodes = {}
with open("data/day6.txt") as file:
    for line in file:
        node, edges = line.strip().split("-")
        edges = edges.split(",")
        if node in nodes:
            nodes[node] |= set(edges)
        else:
            nodes[node] = set(edges)
        for edge in edges:
            if edge in nodes:
                nodes[edge].add(node)
            else:
                nodes[edge] = set([node])

# find a corner
for node in nodes:
    if len(nodes[node]) == 2:
      curr = node
      break
coords = {curr: (0,0)}

# pick one of the two edges
curr_x = 0
curr_y = 0
for _ in range(int(len(nodes) ** 0.5)):
    for n in nodes[curr]:
      if len(nodes[n]) == 3:
          nodes[curr].remove(n)
          nodes[n].remove(curr)
          curr_x += 1
          coords[n] = (curr_x, curr_y)
          curr = n
          break
      elif len(nodes[n]) == 2:
          nodes[curr].remove(n)
          nodes[n].remove(curr)
          curr_x += 1
          coords[n] = (curr_x, curr_y)
          break

row = [k for k in coords.keys()]

for a in range(int(len(nodes) ** 0.5) - 1):
  nextrow = []
  for node in row:
      next_row = nodes[node].pop()
      nodes[next_row].remove(node)
      for inrow in nextrow:
          nodes[next_row].discard(inrow)
          nodes[inrow].discard(next_row)
      nextrow.append(next_row)
      coords[next_row] = (coords[node][0], coords[node][1] + 1)
  row = nextrow
    
for node in coords:
    if coords[node] == (int(len(nodes) ** 0.5) // 2,int(len(nodes) ** 0.5) // 2):
        print(f"Part 1: {node}")
        break

def make_transform_coord(coords,
                         one = (11, 20),
                         two = (10,22),
                         three = (12,20)):
    # translate
    x_trans = one[0] - coords['1'][0]
    y_trans = one[1] - coords['1'][1]
    # rotate
    start = (coords['2'][0] + x_trans, coords['2'][1] + y_trans)
    vec_a = [two[0] - one[0], two[1] - one[1]]
    vec_b = [start[0] - one[0], start[1] - one[1]]
    dot_product = vec_a[0] * vec_b[0] + vec_a[1] * vec_b[1]
    magnitudes = (vec_a[0]**2 + vec_a[1]**2)**0.5 * (vec_b[0]**2 + vec_b[1]**2)**0.5
    angle = acos(dot_product/magnitudes)

    # Transform point three
    three_trans = (coords['3'][0] + x_trans - one[0], coords['3'][1] + y_trans - one[1])
    three_rot = (int(round(three_trans[0]*cos(angle) - three_trans[1]*sin(angle) + one[0])),
                 int(round(three_trans[0]*sin(angle) + three_trans[1]*cos(angle) + one[1])))

    #reflect
    reflect = False
    if three_rot[0] != three[0] or three_rot[1] != three[1]:
        m = (one[1] - two[1])/(one[0] - two[0])
        c = one[1] - m * one[0]
        mdash = -1/m
        reflect = True

    def transform(coord): 
        coord_trans = (coord[0] + x_trans - one[0], coord[1] + y_trans - one[1])
        coord_rot = (int(round(coord_trans[0]*cos(angle) - coord_trans[1]*sin(angle) + one[0])),
                     int(round(coord_trans[0]*sin(angle) + coord_trans[1]*cos(angle) + one[1])))
        if reflect:
          cdash = coord_rot[1] - mdash * coord_rot[0]
          x_swap = (cdash - c)/(m - mdash)
          y_swap = mdash * x_swap + cdash
          move_vec = (2 * (x_swap - coord_rot[0]), 2 * (y_swap - coord_rot[1]))
          coord_refl = (coord_rot[0] + move_vec[0], coord_rot[1] + move_vec[1])
          out = coord_refl
        else:
          out = coord_rot
        return out

    return transform
    
tf = make_transform_coord(coords,
                          (47, 30),
                          (29,59),
                          (56,35))
print(f"Part 2: {tf(coords['2026'])}")