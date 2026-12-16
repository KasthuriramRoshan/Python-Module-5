import numpy as np

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("Enter the array elements:")
arr = []
for i in range(rows):
    row = list(map(int, input().split()))
    arr.append(row)

arr = np.array(arr)
sorted_arr = np.sort(arr, axis=0)

print("Original Array:")
print(arr)

print("Column-wise Sorted Array:")
print(sorted_arr)