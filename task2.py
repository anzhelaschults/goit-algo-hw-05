def binary_search(arr, target):
    """
    Binary search for sorted array with floats.
    Returns tuple:  (number of iterations, upper bound)
    Upper bound = smallest element that is >= target
    """
    left = 0
    right = len(arr) - 1
    iterations = 0
    upper_bound = None
    
    while left <= right:
        iterations += 1
        mid = (left + right) // 2
        
        if arr[mid] == target: 
            # Found exact match
            upper_bound = arr[mid]
            break
        elif arr[mid] > target:
            # Target is in left half
            upper_bound = arr[mid]  # Remember this as potential upper bound
            right = mid - 1
        else:
            # Target is in right half
            left = mid + 1
    
    return (iterations, upper_bound)


# Testing
if __name__ == "__main__":
    my_array = [1.1, 2.3, 3.5, 4.7, 5.9, 7.2, 8.4, 9.6, 10.8]
    
    print("My sorted array:", my_array)
    print()
    
    # Test when element exists
    search_value = 5.9
    result = binary_search(my_array, search_value)
    print(f"Searching for {search_value}:")
    print(f"  Iterations: {result[0]}, Upper bound: {result[1]}")
    
    # Test when element doesn't exist
    search_value = 6.5
    result = binary_search(my_array, search_value)
    print(f"\nSearching for {search_value} (not in array):")
    print(f"  Iterations: {result[0]}, Upper bound: {result[1]}")
    print(f"  (Upper bound {result[1]} is the smallest number >= {search_value})")
    
    # Test with smaller value
    search_value = 0.5
    result = binary_search(my_array, search_value)
    print(f"\nSearching for {search_value} (smaller than all):")
    print(f"  Iterations: {result[0]}, Upper bound:  {result[1]}")
    
    # Test with larger value
    search_value = 12.0
    result = binary_search(my_array, search_value)
    print(f"\nSearching for {search_value} (larger than all):")
    print(f"  Iterations: {result[0]}, Upper bound: {result[1]}")
    print(f"  (None because no element is >= {search_value})")
    
    # One more test
    search_value = 3.5
    result = binary_search(my_array, search_value)
    print(f"\nSearching for {search_value}:")
    print(f"  Iterations: {result[0]}, Upper bound: {result[1]}")