# GIven an integers nums, calculate the pivot index in this array

# The pivot index is the index where the sum of all numbers strictly to the left
# of the index is equal to the sum of all the numbers strictly to the index right

# if the index is on the left edge of the array, then the left sum is 0 because there are no elements to the left.
# This also applies to the right edge of the array

# Return the leftmost pivot index. if no such exist, return -1

class PivotIndex:
    def __init__(self, nums):
        self.nums = nums
        self.sum_total_nums = 0
        for i in nums:
            self.sum_total_nums += i
    
    def solution(self):
        left_sum = 0
        for i in range(len(self.nums)):
            right_sum = self.sum_total_nums - left_sum - self.nums[i]
            if right_sum == left_sum:
                print(i)
                return i
            left_sum += self.nums[i]
        
        print(-1)
        return -1

# Output: 3
nums = [1, 7, 3, 6, 5 ,6]

pv = PivotIndex(nums)
pv.solution()