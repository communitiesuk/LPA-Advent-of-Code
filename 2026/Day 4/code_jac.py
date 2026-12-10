with open('input_jac.txt') as f:
    data = [d.strip() for d in f.readlines()]
    
data_pt2 = "".join(data)

from itertools import cycle, product
    
options = "roygbv"
    
pt1 = 0
for barcode in data:
    letters = set(barcode) - set("?")
    
    if len(letters) == 0:
        pt1 += 1
        continue

    for length in range(len(letters), len(barcode) + 1):
        candidates = product(options, repeat=length)

        for candidate in candidates:
            test = cycle("".join(candidate))
            valid_candidate = True

            for char in barcode:
                test_char = next(test)

                if char != test_char and char != "?":
                    valid_candidate = False
                    break

            if valid_candidate:
                pt1 += len(candidate)
                break

        if valid_candidate:
            break
                
print(f"answer is {pt1}")

data_pt2 = "".join(data)

import re
from itertools import cycle

data_length = len(data_pt2)
for length in range(1, data_length):
    valid_length = True
    test_string = data_pt2[:length]
    if test_string.count("?"):
        index_of_blanks = re.finditer("\?", test_string)
        multiple = data_length // len(test_string)
        for index in index_of_blanks:
            i = index.start()
            for m in range(1, multiple):
                if data_pt2[length * m + i] != "?":
                    test_string = test_string[:i] + data_pt2[length * m + i] + test_string[i + 1:]
                    break
    test_string = cycle(test_string)
    for char in data_pt2:
        test_char = next(test_string)
        if char != test_char and char != "?" and test_char != "?":
            valid_length = False
            break
    if valid_length:
        print(length)
        break