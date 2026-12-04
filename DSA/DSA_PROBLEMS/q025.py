'''q025: last_position(nums, target) returns the position 
of the last place where target appears. If it is not there, 
return -1. Do not use index() or in.
last_position([5, 8, 3, 9], 8) → 1
last_position([3, 7, 3], 3) → 2 (tricky: the target appears twice,
 so we want the last position)
last_position([1, 2, 3], 10) → -1
last_position([6], 6) → 0
last_position([], 5) → -1'''
def last_position(nums,target):
    position = -1
    for i in range(len(nums)):
        if target==nums[i]:
          position=i
    return position
   
print(last_position([5, 8, 3, 9], 8))
print(last_position([3, 7, 3], 3))
print(last_position([1, 2, 3], 10))
print(last_position([6], 6))
print(last_position([], 5))

            

