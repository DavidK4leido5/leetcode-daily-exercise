class TwoSum:
    def __init__(self, nums, target):
        self.nums = nums
        self.target = target

    def result(self):
        map = {}
        for i, num in enumerate(self.nums):
            res = self.target - num
            if res in map:
                print(map[res], i)
                return
            map[num] = i


nums = [2, 7, 11, 15]
target = 9

twoSum = TwoSum(nums, target)
twoSum.result()

