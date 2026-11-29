class RangeSumQuery:
    def __init__(self, nums: list[int]):
        # Create Prefix Sum
        running_sum = 0
        prefix_array = [0]
        for i in nums:
            running_sum += i
            prefix_array.append(running_sum)
        
        self.nums = prefix_array

    def sumRange(self, left: int, right: int):
        print(self.nums[right + 1] - self.nums[left])


# Given an integer array nums, handle multiple queries of the following type:

# Calculate the sum of the elements of nums between indices left and right
# inclusive where left <= right.

# Implement the NumArray class
# NumArray(int[] nums) initialize the object with the integer array nums.
# int sumRange(int left, int right) Return the sum of the elements of nums between
# indices left and right inclusive. (i.e. nums[left] + nums[right] + ... + nums[right]).

# Example
# ["NumArray", "sumRange", "sumRange", "sumRange"]
# Input:
# [[[-2, 0, 3, -5 , 2, -1]], [0, 2], [2, 5], [0, 5]]
# Output:
# [null, 1, -1, -3]

nums = [-2, 0, 3, -5 , 2, -1]
rsq = RangeSumQuery(nums)
rsq.sumRange(0, 5)
