

# Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.


# Input: nums = [1,2,3,1]

# Output: true

# Explanation:

# The element 1 occurs at the indices 0 and 3.


# Input: nums = [1,2,3,4]

# Output: false

# Explanation:

# All elements are distinct.



def contain_duplicat(nums : [int]):
    seen = set()
    for i in nums:
        if i in seen:
            return True
        else:
            seen.add(i)
    return False


print(contain_duplicat([1,2,3,4]))