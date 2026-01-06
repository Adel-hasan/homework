import numpy as np

# Given array
arr = np.array([[10, 20, 30],
                [40, 50, 60],
                [70, 80, 90]])

print("Original array:\n", arr)

# 1) Indexing: third row, first column
print("\n1) Element in 3rd row, 1st column:", arr[2, 0])

# 2) Slicing: second column
print("\n2) Second column:", arr[:, 1])

# 3) Data type of array elements
print("\n3) Data type:", arr.dtype)

# 4) Copy: modify first element and check original
arr_copy = arr.copy()
arr_copy[0, 0] = 999
print("\n4) After modifying copy:")
print("Copy:\n", arr_copy)
print("Original (should NOT change):\n", arr)

# 5) View: modify first element and check original
arr_view = arr.view()
arr_view[0, 0] = 111
print("\n5) After modifying view:")
print("View:\n", arr_view)
print("Original (should change now):\n", arr)

# 6) Shape of the array
print("\n6) Shape:", arr.shape)

# 7) Loop: print each element with position (row, col)
print("\n7) Elements with positions:")
for i in range(arr.shape[0]):
    for j in range(arr.shape[1]):
        print(f"arr[{i},{j}] = {arr[i, j]}")

# 8) New array same shape and join vertically and horizontally
arr2 = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])

vertical_join = np.vstack((arr, arr2))
horizontal_join = np.hstack((arr, arr2))

print("\n8) New array:\n", arr2)
print("Vertical join (vstack):\n", vertical_join)
print("Horizontal join (hstack):\n", horizontal_join)

# 9) Split into three smaller arrays based on columns
splits = np.hsplit(arr, 3)
print("\n9) Split by columns:")
for idx, s in enumerate(splits, start=1):
    print(f"Part {idx}:\n{s}")

# 10) Search for position of value 60
pos = np.argwhere(arr == 60)
print("\n10) Position(s) of 60:", pos)  # gives row,col

# 11) Sort each row ascending
sorted_rows = np.sort(arr, axis=1)
print("\n11) Each row sorted ascending:\n", sorted_rows)

# 12) Filtering: elements greater than 50
filtered = arr[arr > 50]
print("\n12) Elements > 50:", filtered)

# 13) Random 2x3 array integers between 1 and 100
rand_arr = np.random.randint(1, 101, size=(2, 3))
print("\n13) Random 2x3 array (1..100):\n", rand_arr)

# 14) NumPy ufunc example: add OR sqrt
added = np.add(arr, 5)
print("\n14) np.add(arr, 5):\n", added)

# (Optional) Another ufunc: sqrt (note: will be float)
sqrt_arr = np.sqrt(arr)
print("\n(Extra) np.sqrt(arr):\n", sqrt_arr)
