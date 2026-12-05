'''Problem q026
You now have every piece, so you write the whole function.
q026: bubble_sort(nums) sorts the list from small to big by swapping
neighbours, and returns the list. Do not use sort() or sorted().
bubble_sort([4, 1, 3, 2]) → [1, 2, 3, 4]
bubble_sort([5, 2, 8, 1, 9]) → [1, 2, 5, 8, 9]
bubble_sort([1, 2, 3]) → [1, 2, 3] (already sorted)
bubble_sort([3, 3, 1]) → [1, 3, 3] (tricky: equal numbers)
bubble_sort([7]) → [7]
bubble_sort([]) → [] (tricky: an empty list)'''
def bubble_sort(nums):
    for round_number in range(len(nums) - 1):
     for i in range(len(nums)-1):
        if nums[i]>nums[i+1]:
            nums[i],nums[i+1]=nums[i+1],nums[i]
    return nums
print(bubble_sort([4, 1, 3, 2]))
print(bubble_sort([5, 2, 8, 1, 9]))
print(bubble_sort([1, 2, 3]))
print(bubble_sort([3, 3, 1]))
print(bubble_sort([7]))
print(bubble_sort([]))
   