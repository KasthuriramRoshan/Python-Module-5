import pandas as pd

student_data1 = {
    'Name': ['John', 'Alice', 'Bob'],
    'Marks': [85, 90, 78]
}

student_data2 = {
    'Name': ['David', 'Emma', 'Ryan'],
    'Marks': [88, 92, 81]
}

df1 = pd.DataFrame(student_data1)
df2 = pd.DataFrame(student_data2)

result = pd.concat([df1, df2], axis=0)

print(result)