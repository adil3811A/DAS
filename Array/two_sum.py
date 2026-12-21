# You are given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

# You may assume that each input would have exactly one solution, and you may not use the same element twice.

# You can return the answer in any order.



# Input: nums = [2,7,11,15], target = 9

# Output: [0,1]


def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}  # Stores {number: index}

    for i in range(len(nums)):
        current_num = nums[i]
        complement = target - current_num
        
        if complement in seen:
            return [seen[complement], i]
        
        seen[current_num] = i


    
# a = {
#         "key1": "valude1",
#         "kay2": "valude2",
#         "kay3": "valude3"
#     }
# print("valude1" in a.values())    
    
    
print(two_sum([2,7,11,15], 9)) #[0 , 1]

