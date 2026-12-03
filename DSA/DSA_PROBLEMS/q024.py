'''q024: has_negative(nums) returns True if the list has any negative number, otherwise False.

has_negative([3, -1, 5]) → True
has_negative([2, 4, 6]) → False
has_negative([0, 5]) → False (tricky: 0 is not negative)
has_negative([]) → False (tricky: an empty list)'''
def has_negative(nums):
    for n in nums:
        if n < 0:
            return True  # early answer, inside the loop
    return False             # nothing found, after the loop
print(has_negative([3, -1, 5]))  # True
print(has_negative([2, 4, 6]))   # False
print(has_negative([0, 5]))      # False
print(has_negative([]))          # False