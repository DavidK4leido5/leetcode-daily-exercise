class RemoveDuplicates():
    def __init__(self, nums):
        self.nums = nums

    def solution(self):
        if not self.nums:
            print(0, self.nums)
            return 0

        k = 0
        slow = 0
        fast = 1

        while fast < len(self.nums):
            if self.nums[slow] == self.nums[fast]:
                self.nums[fast] = "_"
            else:
                self.nums[slow+1], self.nums[fast] = self.nums[fast], self.nums[slow+1]
                slow += 1
            fast += 1

        k = slow + 1
        print(k, self.nums)
        return k
    
    def solution2(self):
        n = len(self.nums)
        w = 1
        for i in range(1,n):
            if self.nums[i] != self.nums[i-1]:
                self.nums[w] = self.nums[i]
                w += 1
        print(w)
        return w


# Given a integer array nums sorted in non-decreasing order, remove the duplicates in place
# such that each unique element appears only once. The relative ordr of the elements should
# be kept the same

# SINCE IT is impossible to change the length of the array in some languages, you must instead
# have the result be placed in the frst part of the array nums. More formally, if there are k
# elements after removing the duplicates, then the first k elements of nums should hold the final
# result. It does not matter what you leave beyond the first k elements

# Return k after placing the final result in the first k slots of nums

# DO no allocate extra space for another array. You must do this by modifying the input array in
# place with O(1) extra memory.

# Example
# Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]

# Your function should return k = 5, with the first elements of nums being 0, 1, 2, 3 and 4
# respectively.

nums = [0,0,1,1,1,2,2,3,3,4]
# [0,_,1,1,1,2,2,3,3,4]
# [0,1,_,1,1,2,2,3,3,4]
rd = RemoveDuplicates(nums)
rd.solution()