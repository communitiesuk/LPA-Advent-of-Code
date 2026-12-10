with open("data/day3.txt") as file:
    day3 = [list(line.strip()) for line in file]

d3len = len(day3)
d3width = len(day3[0])
corners = set()
count1 = 0
def is_square_add(top_left, top_right):
    # This is a terrible function that uses side effects
    side_dims = (top_right[0] - top_left[0], top_right[1] - top_left[1])
    these_corners = tuple(
        sorted(
            [tuple(top_left),
             tuple(top_right),
             (top_left[0] + side_dims[1],top_left[1] - side_dims[0]),
             (top_right[0] + side_dims[1],top_right[1] - side_dims[0])]
             ))
    # Check all positive
    if these_corners in corners:
        return False
    for corner in these_corners:
        if not (corner[0] >= 0 and corner[0] < d3len and corner[1] >=0 and corner[1] < d3width):
            return False
        elif day3[corner[0]][corner[1]] != '#':
            return False

    corners.add(these_corners)
    return True


trees = []
for left in range(d3width ):
    for row in range(d3len):
        if day3[row][left] == '#':
            trees.append([row, left])

for i in range (len(trees) - 1):
    for j in range(i+1, len(trees)):
        is_sq = is_square_add(trees[i], trees[j])
        if is_sq and trees[i][0] == trees[j][0]:
            count1 += 1
print(f"Part 1: {count1}")
print(f"Part 2: {len(corners)}")
