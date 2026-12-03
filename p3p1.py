tree_map = []
with open("input.text") as file:
    for r in file:
        tree_map.append(list(r.strip()))

count = 0
for r1 in range(len(tree_map)):
    for c1 in range(len(tree_map[r1])):
        if tree_map[r1][c1] != "#":
            continue
        for r2 in range(r1 + 1, len(tree_map)):
            c2 = c1 + r2 - r1
            if c2 >= len(tree_map[r1]) or c2 >= len(tree_map[r2]):
                continue
            if tree_map[r1][c2] == "#" and tree_map[r2][c1] == "#" and tree_map[r2][c2] == "#":
                count += 1
print(count)
