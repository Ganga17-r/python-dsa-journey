'''Problem q028: count the swaps
This is a new twist on your bubble sort.
It tests whether you really understand where the swap happens.
q028: count_swaps(nums) runs bubble sort on the list, 
and returns how many swaps were made.
count_swaps([4, 1, 3, 2]) → 4
count_swaps([1, 2, 3]) → 0 (already sorted, no swaps)
count_swaps([3, 2, 1]) → 3
count_swaps([5, 2, 8, 1, 9]) → 4
count_swaps([3, 3, 1]) → 2 (tricky: equal numbers are not swapped)
count_swaps([7]) → 0
count_swaps([]) → 0'''
def count_swaps(nums):
    count=0
    for p in range(len(nums)-1):#p is pass_no
        for i in range(len(nums)-1):
            if nums[i]>nums[i+1]:
                nums[i],nums[i+1]=nums[i+1],nums[i]
                count=count+1#
    return count
print(count_swaps([4, 1, 3, 2]))
print(count_swaps([1, 2, 3]))
print(count_swaps([3, 2, 1]))
print(count_swaps([5, 2, 8, 1, 9]))
print(count_swaps([3, 3, 1]))
print(count_swaps([7]))
print(count_swaps([]))