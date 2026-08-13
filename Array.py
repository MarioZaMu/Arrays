# ===== POINT 1 =====
print("=== DECLARATION ===")
my_list = ["Peak", "Mortal Kombat X", "Minecraft", "Terraria", "Valorant"]
my_matrix = [[45, 83, 64],
            [12, 61, 11], 
            [22, 38, 875]
]

print(f"List: {my_list}")
print(f"Matrix: {my_matrix}")

# ===== POINT 2 =====
print("\n=== ACCESS ===")
print(f"Second element: {my_list[1]}")
print(f"Row 2, Column 2: {my_matrix[1][1]}")

# ===== POINT 3 =====
print("\n=== INSERTION AND DELETION ===")
my_list.insert(2, "Estructura de datos")
print(f"List after insertion: {my_list}")

deleted = my_matrix[2].pop(2)
print(f"Element deleted from Row 3, Col 3: {deleted}")
print(f"Matrix after deletion: {my_matrix}")

# ===== POINT 4 =====
print("\n=== SEARCH ===")
index = my_list.index("Estructura de datos")
print(f"'Estructura de datos' is at index: {index}")

value = 5
if value in my_matrix[1]:
    idx = my_matrix[1].index(value)
    print(f"{value} is in Row 2, Column {idx+1}")
else:
    print(f"{value} not found in Row 2")
