'''Problem q023
You now have every piece, so you write the whole function.
q023: binary_search(nums, target) returns the position of
 target in a sorted list. If it is not there, return -1. 
 Do not use index() or in.
binary_search([1, 3, 5, 7, 9, 11, 13], 3) → 1
binary_search([1, 3, 5, 7, 9, 11, 13], 11) → 5
binary_search([2, 4, 6, 8], 8) → 3
binary_search([1, 3, 5], 0) → -1 (smaller than everything)
binary_search([1, 3, 5], 7) → -1 (bigger than everything)
binary_search([6], 6) → 0
binary_search([], 5) → -1 (tricky: an empty list)'''
def binary_search(nums, target):
    low = 0
    high = len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
print(binary_search([1, 3, 5, 7, 9, 11, 13], 3)) 
print(binary_search([1, 3, 5, 7, 9, 11, 13], 11))
print(binary_search([2, 4, 6, 8], 8))
print(binary_search([1, 3, 5], 0))
print(binary_search([1, 3, 5], 7))
print(binary_search([6], 6))
print(binary_search([], 5))