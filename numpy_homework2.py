import numpy as np

arr = np.array([[10, 20, 30],
                [40, 50, 60],
                [70, 80, 90]])

print("Original Array:\n", arr)

print("\n1) Element at third row, first column:", arr[2, 0])

print("\n2) Second column:", arr[:, 1])

print("\n3) Data type:", arr.dtype)

arr_copy = arr.copy()
arr_copy[0, 0] = 999
print("\n4) Copy modified:")
print("Copy:\n", arr_copy)
print("Original (unchanged):\n", arr)

arr_view = arr.view()
arr_view[0, 0] = 111
print("\n5) View modified:")
print("View:\n", arr_view)
print("Original (affected):\n", arr)

print("\n6) Shape of array:", arr.shape)

print("\n7) Elements with positions:")
for i in range(arr.shape[0]):
    for j in range(arr.shape[1]):
        print(f"Element at row {i}, column {j}: {arr[i, j]}")

new_arr = np.array([[1, 2, 3],
                    [4, 5, 6],
                    [7, 8, 9]])

vertical_join = np.vstack((arr, new_arr))
horizontal_join = np.hstack((arr, new_arr))

print("\n8) Vertical Join:\n", vertical_join)
print("\nHorizontal Join:\n", horizontal_join)

split_arrays = np.hsplit(arr, 3)
print("\n9) Split arrays by columns:")
for idx, sub_arr in enumerate(split_arrays):
    print(f"Array {idx+1}:\n{sub_arr}")

position = np.where(arr == 60)
print("\n10) Position of value 60 (row, column):", position)

sorted_rows = np.sort(arr, axis=1)
print("\n11) Sorted rows:\n", sorted_rows)

filtered = arr[arr > 50]
print("\n12) Elements greater than 50:", filtered)

random_array = np.random.randint(1, 101, size=(2, 3))
print("\n13) Random 2x3 array:\n", random_array)

added_array = np.add(arr, 5)
sqrt_array = np.sqrt(arr)

print("\n14) np.add(arr, 5):\n", added_array)
print("\nnp.sqrt(arr):\n", sqrt_array)
