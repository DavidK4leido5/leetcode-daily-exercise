# Given an integer array nums, find the subarray with the largest sum, and return its sum.
class MaximumSubArray:
    def __init__(self, nums):
        self.nums = nums

    def solution(self):
        nums = self.nums
        max_sub = nums[0]
        cur_sum = 0
        
        for n in nums:
            if cur_sum < 0:
                cur_sum = 0
            cur_sum += n
            max_sub = max(max_sub, cur_sum)

        print(max_sub)
        return max_sub

    def solution2(self):
        max_sub = nums[0]
        cur_sum = 0

        for n in nums:
            if cur_sum < 0:
                cur_sum = 0
            cur_sum += n
        
        if result < total:
            result = total

        print(max_sub)
        return max_sub


# Output: 6
# Explanation: The subarray [4,-1,2,1] has the largest sum 6.

nums = [-2,1,-3,4,-1,2,1,-5,4]