import re
import numpy as np
from ortools.sat.python import cp_model

with open('input_jac.txt') as f:
    data = [d.strip() for d in f.readlines()]
    
indicators = [list(re.findall(r'\[(.*)\]', d)[0]) for d in data]
button_sets = [re.findall(r'(\(.+?\))', d) for d in data]
button_sets = [[list(map(int, re.findall('\d', n))) for n in numbers] for numbers in button_sets]
joltages = [re.findall(r'(\{.+?\})', d)[0] for d in data]
joltages = [list(map(int, re.findall(r'\d+', j))) for j in joltages]

def press_button(current, button):
    for effect in button:
        if current[effect] == '.':
            current = current[:effect] + ['#'] + current[effect + 1:]
        else:
            current = current[:effect] + ['.'] + current[effect + 1:]
    return current

def count_presses(target, current, buttons):
    visited = {tuple(current)}
    candidates = [current]
    presses = 0
    while target not in candidates:
        presses += 1
        temp_candidates = []
        for candidate in candidates:
            for b in buttons:
                new_candidate = press_button(candidate, b)
                if tuple(new_candidate) not in visited:
                    visited.add(tuple(new_candidate))
                    temp_candidates.append(new_candidate)
        candidates = temp_candidates
    return presses

pt1 = []
for i, b, j in zip(indicators, button_sets, joltages):
    start = ['.'] * len(i)
    current = [0] * len(i)
    pt1.append(count_presses(i, start, b))
    
print(sum(pt1))


# b = np.array(joltages)

# def solve_integer_system(A, b):
#     # 1. Initialize the model
#     model = cp_model.CpModel()
    
#     num_vars = len(A[0])
#     num_constraints = len(A)
    
#     # 2. Define variables (strictly positive integers: >= 1)
#     # If 0 is allowed, change the lower bound from 1 to 0
#     # Replace 100000 with a reasonable upper bound for your puzzle input
#     x = [model.NewIntVar(1, 100000, f'x_{i}') for i in range(num_vars)]
    
#     # 3. Add the Ax = b constraints
#     for i in range(num_constraints):
#         # Express the linear combination: A[i][0]*x[0] + A[i][1]*x[1] + ...
#         linear_combination = sum(A[i][j] * x[j] for j in range(num_vars))
        
#         # Enforce equality to b[i]
#         model.Add(linear_combination == b[i])
        
#     # 4. Optional: Define an Objective Function
#     # (e.g., Minimize total button presses: sum(x))
#     model.Minimize(sum(x))
    
#     # 5. Solve
#     solver = cp_model.CpSolver()
#     status = solver.Solve(model)
    
#     # 6. Extract results
#     if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
#         solution = [solver.Value(x[i]) for i in range(num_vars)]
#         return solution
#     else:
#         return "No solution found"

# def convert_button_sets(button_sets, indcators):
#     A = np.zeros(len(button_sets), len(indcators))
#     for button_set, indicator in zip(button_sets, indicators):
#         for button, i in zip(button, i):
#             A[]

joltages = [np.array(jolt) for jolt in joltages]
A = [
    np.array([
        [int(j in row) for j in range(max(max(row) for row in group) + 1)]
        for row in group
    ])
    for group in button_sets
]

data = {"a": 1
        
    
}