# apologies for the dogshit

with open("input.text") as file:
    instruction = list(file.readline().strip())

elements = "roygbv"

def position_ind(first: int, second: int):
    x, y = elements.find(first), elements.find(second)
    answer = y - x
    if answer <= 0:
        answer += 6
    return answer

curr = "r"
total = 0 
while instruction:
    instruction.sort(key = lambda x: position_ind(x, curr))
    total += position_ind(instruction[-1], curr)
    curr = instruction[-1]
    instruction.pop()
print(total)
