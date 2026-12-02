with open('input_jac.txt') as f:
    data = list(f.read())
    
rainbow = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

pt1 = 0
start = "r"
for waypoint in data:
    if rainbow[start] < rainbow[waypoint]:
        pt1 += rainbow[waypoint] - rainbow[start]
    elif rainbow[start] > rainbow[waypoint]:
        pt1 += 6 - rainbow[start] + rainbow[waypoint]
    else:
        pt1 += 6
    start = waypoint
        
print(pt1)

r = data.count("r")
o = data.count("o")
y = data.count("y")
g = data.count("g")
b = data.count("b")
v = data.count("v")
sorted_waypoints = "r" * r + "v" * v + "b" * b + "g" * g + "y" * y + "o" * o

pt2 = 0
start = "r"
for waypoint in sorted_waypoints:
    if rainbow[start] < rainbow[waypoint]:
        pt2 += rainbow[waypoint] - rainbow[start]
    elif rainbow[start] > rainbow[waypoint]:
        pt2 += 6 - rainbow[start] + rainbow[waypoint]
    else:
        pt2 += 6
    start = waypoint
    
print(pt2)