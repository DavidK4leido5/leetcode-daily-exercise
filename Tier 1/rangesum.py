class RangeSum:
    def __init__(self, nums):
        self.nums = nums

    def solution_sorted_array(self):
        sorted_nums = sorted(self.nums)
    
        for i in range(len(sorted_nums)):
            if i != sorted_nums[i]:
                print(i)
                return
                
        print(len(sorted_nums))

    def solution(self):
        n = len(self.nums)
        i = 0
        while i < n:
            val = self.nums[i]
            if val < n and val != i:
                self.nums[val], self.nums[i] = self.nums[i], self.nums[val]
            else:
                i += 1
        
        for i in range(n):
            if self.nums[i] != i:
                print(i)
                return

        print(n)

    def solution_hash_map(self):
        n = len(self.nums)

        remaining = dict.fromkeys(range(n + 1), True)

        for num in self.nums:
            remaining.pop(num, None)
            
        print(next(iter(remaining)))

    def solution_xor(self):
        res = len(self.nums)
        for i in range(len(self.nums)):
            res ^= i ^ self.nums[i]
        
        print(res)

    def solution_sum(self):
        res = len(self.nums) # 4

        for i in range(len(self.nums)): # 3 -> 0, 1, 2
            res += (i - self.nums[i]) 

        print(res)

# Missing Number (LeetCode 268) asks you to find the single missing
# integer from an array containing n distinct numbers taken from the range 0 to n.

# Output: 2
nums = [3, 0, 2, 1, 4]
nums2 = [4,9,8,5,0,1,2]
rangesum = RangeSum(nums)
rangesum.solution_sum()