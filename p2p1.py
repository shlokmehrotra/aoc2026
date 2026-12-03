with open("input.text") as file:
    instruction = file.readline().strip()

elements = "oygbvr"

instruction_index = 0
counter = 0
while instruction_index < len(instruction):
    curr_index = elements[counter % len(elements)]
    curr_instruction = instruction[instruction_index] 
    if curr_index == curr_instruction:
        instruction_index += 1
    counter += 1
print(counter)