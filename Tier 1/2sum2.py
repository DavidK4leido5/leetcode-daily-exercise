class TwoSumII:
    def __init__(self, nums):
        self.nums = sorted(nums)

    def solution(self):
        print(self.nums)
        left = 0
        right = len(self.nums) - 1
        target = 3

        while left < right:
             current_sum = self.nums[left] + self.nums[right]

            if current_sum > target:
                right -= 1
            elif current_sum < target:
                left += 1
            else:
                print(left + 1, right + 1)
                return [left + 1, right + 1]
        
        print(-1)


nums = [-3, 3, 4, -3, 1, 2]

twosum2 = TwoSumII(nums)
twosum2.solution()