from quopri import decode


with open('input_jac.txt') as f:
    data = [d.strip() for d in f.readlines()]
    
def decode_instruction(instruction):
    instruction = instruction.split(" ")
    if instruction[0] == "value":
        return int(instruction[1]), int(instruction[-1])
    else:
        return (
            int(instruction[1]), 
            instruction[5], 
            int(instruction[6]), 
            instruction[-2], 
            int(instruction[-1])
            )
        
def do_instruction(decoded_instruction, bots, outputs):
    if len(decoded_instruction) == 2:
        value, bot = decoded_instruction
        if bot in bots:
            bots[bot] + [value]
        else: 
            bots[bot] = [value]
    else:
        source_bot, low_type, low_id, high_type, high_id = decoded_instruction
        if source_bot in bots:
            if len(bots[source_bot]) == 2:
                if low_type == "output":
                    outputs[low_id] = min(bots[source_bot])
                else:
                    if low_id in bots:
                        bots[low_id] += [min(bots[source_bot])]
                    else:
                        bots[low_id] = [min(bots[source_bot])]
                if high_type == "output":
                    outputs[high_id] = max(bots[source_bot])
                else:
                    if high_id in bots:
                        bots[high_id] += [max(bots[source_bot])]
                    else:
                        bots[high_id] = [max(bots[source_bot])]
            
    
# from itertools import cycle
# data = cycle(data)

# bots = {}
# outputs = {}
# comparison = False
# while not comparison:
#     instruction = next(data)