import numpy as np

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("Enter array elements:")
arr = []
for i in range(rows):
    arr.append(list(map(int, input().split())))

arr = np.array(arr)

print("Enter new column elements:")
new_col = list(map(int, input().split()))

arr = np.delete(arr, 1, axis=1)
arr = np.insert(arr, 1, new_col, axis=1)

print("Updated Array:")
print(arr)