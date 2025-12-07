def binary_search_float(arr, target):
    left = 0
    right = len(arr) - 1
    iterations = 0
    upper_bound = None
    
    while left <= right:
        iterations += 1
        mid = left + (right - left) // 2
        
        if arr[mid] == target:
            upper_bound = arr[mid]
            return (iterations, upper_bound)
        elif arr[mid] < target:
            left = mid + 1
        else:
            upper_bound = arr[mid]
            right = mid - 1
    
    if upper_bound is None and left < len(arr):
        upper_bound = arr[left]
    
    return (iterations, upper_bound)

test_array = [0.5, 1.5, 2.5, 3.5, 4.5, 5.5]

test_cases = [
    (0.5, (1, 0.5)),      
    (5.5, (3, 5.5)),       
    (2.5, (1, 2.5)),      
    (3.0, (3, 3.5)),      
    (0.0, (3, 0.5)),      
    (6.0, (3, None)),     
]

for target, expected in test_cases:
    result = binary_search_float(test_array, target)
    print(f"Target: {target}, Result: {result}, Expected: {expected}")