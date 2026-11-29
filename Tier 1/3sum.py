class Three_Sum:
      def __init__(self, nums):
        self.nums = sorted(nums)

    def calc(self):
        result = []
        for i in range(len(self.nums) - 2):
            if i > 0 and self.nums[i] == self.nums[i - 1]:
                continue

            left = i + 1
            right = len(self.nums) - 1

            while left < right:
                total = self.nums[i] + self.nums[left] + self.nums[right]

                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    result.append([self.nums[i], self.nums[left], self.nums[right]])
                    left += 1
                    right -= 1
                    while left < right and self.nums[left] == self.nums[left - 1]:
                        left += 1

        return result

nums = [-1, 0, 1, 2, -1, -4]
ts = Three_Sum(nums)
ts.calc()