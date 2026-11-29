class MoveZeroes:
    def __init__(self, nums):
        self.nums = nums

    def twoPointers(self):
        read = write = 0
        while True:
            if read >= len(self.nums):
                print(self.nums)
                return

            if self.nums[read] != 0:
                if write != read:
                    self.nums[write], self.nums[read] = self.nums[read], self.nums[write]
                write += 1
                read += 1
            
            else:
                read += 1

nums = [1,3,4,0,2,5,0,12]

mz = MoveZeroes(nums)
mz.twoPointers();