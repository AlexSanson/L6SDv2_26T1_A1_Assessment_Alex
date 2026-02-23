import pandas as pd
import time
import os

# Locate and map Excel file path
xlsx_path = os.path.join(os.path.dirname(__file__), "BirthWeight.xlsx")
data = pd.read_excel(xlsx_path)

# The column that the data will be sorted by
column = 'BirthWeight'

# Sample size for preview
sample = 10

# Print unsorted table sample
print(f"Initial preview — showing first {sample} rows (of {len(data)})")
print(data.head(sample))

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j][0] > arr[j + 1][0]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j][0] < arr[min_idx][0]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i][0] <= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2][0]
    left = [x for x in arr if x[0] < pivot]
    middle = [x for x in arr if x[0] == pivot]
    right = [x for x in arr if x[0] > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)


if column not in data.columns: # Check if the column exists in the table
    raise KeyError(f"No {column} column found in the dataset.")

# Create (value, index) pairs for sorting
indexed_data = [(data[column].iloc[i], i) for i in range(len(data))]

# Bubble sort
t0 = time.perf_counter() # Start timer
sorted_data = bubble_sort(indexed_data.copy()) # Sort data
b_time = round(time.perf_counter() - t0, 6) # Stop timer and calculate time taken
# Reformat table so the sorted data aligns with the original data in the row
b_table = data.iloc[[x[1] for x in sorted_data]].reset_index(drop=True)
# Show results
print(f"\nBubble sort (by {column}) — time:", b_time)
print(f"Showing first {sample} rows (of {len(b_table)})")
print(b_table.head(sample).to_string(index=False))

# Selection sort
t0 = time.perf_counter()
sorted_data = selection_sort(indexed_data.copy())
s_time = round(time.perf_counter() - t0, 6)
s_table = data.iloc[[x[1] for x in sorted_data]].reset_index(drop=True)
print(f"\nSelection sort (by {column}) — time:", s_time)
print(f"Showing first {sample} rows (of {len(s_table)})")
print(s_table.head(sample).to_string(index=False))

# Merge sort
t0 = time.perf_counter()
sorted_data = merge_sort(indexed_data.copy())
m_time = round(time.perf_counter() - t0, 6)
m_table = data.iloc[[x[1] for x in sorted_data]].reset_index(drop=True)
print(f"\nMerge sort (by {column}) — time:", m_time)
print(f"Showing first {sample} rows (of {len(m_table)})")
print(m_table.head(sample).to_string(index=False))

# Quick sort
t0 = time.perf_counter()
sorted_data = quick_sort(indexed_data.copy())
q_time = round(time.perf_counter() - t0, 6)
q_table = data.iloc[[x[1] for x in sorted_data]].reset_index(drop=True)
print(f"\nQuick sort (by {column}) — time:", q_time)
print(f"Showing first {sample} rows (of {len(q_table)})")
print(q_table.head(sample).to_string(index=False))