def binary_search(patient_ids, target):
    left = 0
    right = len(patient_ids) - 1

    while left <= right:
        mid = (left + right) // 2
        if patient_ids[mid] < target:  
            left = mid + 1
        elif patient_ids[mid] > target: 
            right = mid - 1
        else:
            return mid
    return -1

patient_ids = [1001, 1005, 1010, 1013, 1021, 1030, 1040, 1050, 1062, 1075]
print(binary_search(patient_ids, 1040))