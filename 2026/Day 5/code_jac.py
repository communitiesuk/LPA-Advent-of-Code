from itertools import product

options = range(1, 10)
perms = product(options, repeat=3)

def append_x(display, x):
    if display == 0:
        return x
    elif len(str(display)) == 4:
        return display
    else:
        return int(str(display) + str(x))
    
def switch(display, x, y):
    str_display = str(display)
    return int(str_display.replace(str(x), str(y)))
    
def backspace(display):
    str_display = str(display)
    if len(str_display) == 1:
        return 0
    return int(str_display[:-1])    
    
def multiply_x(display, x):
    if len(str(display * x)) > 4:
        return display
    return display * x

def divide_x(display, x):
    return display // x

def oct_display(display):
    working_display = display
    if display == 0:
        return 0
    digits = []
    while working_display !=0:
        digits.append(working_display % 8)
        working_display = working_display // 8
    if len("".join(map(str, reversed(digits)))) > 4:
        return display
    return int("".join(map(str, reversed(digits))))

results = set()
for perm in perms:
    display = 0
    for p in perm:
        if p == 1:
           display = multiply_x(display, 6)
        elif p == 2:
            display = append_x(display, 4)
        elif p == 3:
            display = oct_display(display)
        elif p == 4:
            display = append_x(display, 7)
        elif p == 5:
            display = backspace(display)
        elif p == 6:
            display = multiply_x(display, 9)
        elif p == 7:
            display = switch(display, 1, 9)
        elif p == 8:
            display = divide_x(display, 2)
        elif p == 9:
            display = switch(display, 0, 9)
            
    results.add(display)
    
pt1 = sum(results)
print(pt1)

results = set([0])
results_size = 0

while True:
    previous_size = len(results)

    for result in results.copy():
        
        buttons = [
            multiply_x(result, 6), 
            append_x(result, 4), 
            oct_display(result), 
            append_x(result, 7), 
            backspace(result), 
            multiply_x(result, 9), 
            switch(result, 1, 9), 
            divide_x(result, 2), 
            switch(result, 0, 9)
            ]
        
        for button in buttons:
            results.add(button)

    if len(results) == previous_size:
        break
            
print(sum(results))
    