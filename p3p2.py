tree_map = []
with open("input.text") as file:
    for r in file:
        tree_map.append(list(r.strip()))

count = 0
for r1 in range(len(tree_map)):
    for c1 in range(len(tree_map[r1])):
        if tree_map[r1][c1] != "#":
            continue
        for r2 in range(r1, len(tree_map)):
            for c2 in range(c1 + 1, len(tree_map[r2])):
                if tree_map[r2][c2] != "#":
                    continue
                # rotation
                dr, dc = r2 - r1, c2 - c1
                r3, c3 = r1 + dc, c1 - dr
                r4, c4 = r2 + dc, c2 - dr
                if r4 >= len(tree_map) or c3 < 0:
                    continue
                if c3 >= len(tree_map[r3]) or c4 >= len(tree_map[r4]):
                    continue
                if tree_map[r3][c3] == "#" and tree_map[r4][c4] == "#":
                    count += 1
print(count)
