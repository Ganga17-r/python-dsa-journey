'''Problem q027: 
q027: bubble_sort_desc(nums) sorts the list from big
to small by swapping neighbours, and returns the list. 
Do not use sort() or sorted().
bubble_sort_desc([4, 1, 3, 2]) → [4, 3, 2, 1]
bubble_sort_desc([5, 2, 8, 1, 9]) → [9, 8, 5, 2, 1]
bubble_sort_desc([1, 2, 3]) → [3, 2, 1]
bubble_sort_desc([3, 3, 1]) → [3, 3, 1] (tricky: equal numbers)
bubble_sort_desc([7]) → [7]
bubble_sort_desc([]) → []'''
def bubble_sort_desc(nums):
    for p in range(len(nums)-1):
         for i in range(len(nums)-1):
              if nums[i]<nums[i+1]:
                   nums[i+1],nums[i]=nums[i],nums[i+1]
    return nums
print(bubble_sort_desc([4, 1, 3, 2]))
print(bubble_sort_desc([5, 2, 8, 1, 9]))
print(bubble_sort_desc([1, 2, 3]))
print(bubble_sort_desc([3, 3, 1]))
print(bubble_sort_desc([7]))
print(bubble_sort_desc([]))