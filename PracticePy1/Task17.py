matrix = [[1, 2, 3], [4, 5, 6]]

flat = []
for row in matrix:          # 1. Outer loop
    for num in row:         # 2. Inner loop
        flat.append(num)    # 3. Result

print(flat)  # [1, 2, 3, 4, 5, 6]