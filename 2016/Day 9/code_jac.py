with open('input_jac.txt') as f:
    data = f.read()
   
import re
pointer = 0
pt1 = 0
while pointer < len(data):
    marker = re.search("\(\d+x\d+\)", data[pointer:])
    if marker:
        select, repeat = [int(i) for i in marker[0][1:-1].split("x")]
        start_marker, end_marker = marker.span()
        pt1 += start_marker + (select * repeat)
        pointer += end_marker + select
    else:
        pt1 += len(data) - pointer
        pointer = len(data)
        
print(pt1)
    
markers = re.finditer("\(\d+x\d+\)", data)
# start, end, selection, repeat
marker_data = [
    [match.span()[0],
     match.span()[1],
     int(match[0][1:-1].split("x")[0]),
     int(match[0][1:-1].split("x")[1])] for match in markers
    ]

import copy

running_totals = copy.deepcopy(marker_data)

for i, marker in enumerate(marker_data):
    start, end, select, repeat = marker
    for j, MARKER in enumerate(marker_data[i+1:]):
        START, END, SELECT, REPEAT = MARKER
        if end + select >= END:
            running_totals[i+j+1][3] *= repeat
            
running_totals =(
    ([a for a, b in zip(running_totals[:-1], running_totals[1:]) if a[1] != b[0]]) + [running_totals[-1]]
    )

pt2 = sum([select * repeat for _, _, select, repeat in running_totals])
non_marker_chars = len(re.sub("\(.+?\)", "", data))
selections = sum([select for _, _, select, _ in running_totals])
print(pt2 + non_marker_chars - selections)