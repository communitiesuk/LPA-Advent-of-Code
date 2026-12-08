with open('input_jac.txt') as f:
    data = [list(d.strip()) for d in f.readlines()]
    
# data = [
#     ['#', '#', '#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#', '#', '#']
# ]    

x_lim = len(data[0])
y_lim = len(data)

def is_in_bounds(corners, limit):
    if all(x < limit for corner in corners for x in corner):
        return True
    return False

pt1 = 0
pt2 = set()
for y in range(y_lim):
    for x in range(x_lim):
        left = x
        right = x_lim - x - 1
        down = y_lim - y - 1
        up = y
        size = min(right, down) + 1
        for s in range(1, size):
            if (data[y][x] == "#" and
                data[y + s][x] == "#" and
                data[y][x + s] == "#" and
                data[y + s][x + s] == "#"
                ):
                pt1 += 1
        v_tilt_max = min(left, right, down // 2) + 1
        for v_tilt in range(1, v_tilt_max):
            h_tilt_right_max = min(right, down - v_tilt) + 1
            for h_tilt_right in range(1, h_tilt_right_max):
                if (data[y][x] == "#" and
                    data[y + v_tilt][x + h_tilt_right] == "#" and
                    data[y + h_tilt_right][x - v_tilt] == "#" and
                    data[y + h_tilt_right + v_tilt][x + h_tilt_right - v_tilt] == "#"
                    ):
                    pt2.add(((y,x),
                             (y + v_tilt,x + h_tilt_right),
                             (y + h_tilt_right,x - v_tilt),
                             (y + h_tilt_right + v_tilt,x + h_tilt_right - v_tilt)))
            h_tilt_left_max = min(left, down - v_tilt) + 1
            for h_tilt_left in range(1, h_tilt_left_max):
                if (data[y][x] == "#" and
                    data[y + h_tilt_left][x + v_tilt] == "#" and
                    data[y + v_tilt][x - h_tilt_left] == "#" and
                    data[y + v_tilt + h_tilt_left][x - h_tilt_left + v_tilt] == "#"
                    ):
                    pt2.add(((y,x),
                             (y + h_tilt_left,x + v_tilt),
                             (y + v_tilt,x - h_tilt_left),
                             (y + v_tilt + h_tilt_left,x - h_tilt_left + v_tilt)))
        
print(pt1)
print(pt1 + len(pt2))