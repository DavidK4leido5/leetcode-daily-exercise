class MergeSortedArray:
    def __init__(self, nums1, nums2):
        self.nums1 = nums1
        self.nums2 = nums2

    def solution(self):
        num1L = len(self.nums1) - len(self.nums2) - 1
        num2P = len(self.nums2) - 1
        num1R = len(self.nums1) - 1

        while num2P >= 0:
            if num1L >= 0 and self.nums1[num1L] > self.nums2[num2P]:
                self.nums1[num1R] = self.nums1[num1L]
                num1L -= 1
            else:
                self.nums1[num1R] = self.nums2[num2P]
                num2P -= 1
            num1R -= 1

        print(self.nums1)
        return self.nums1

# Given two sorted integer arrays nums1 and nums2,
# merge nums2 into nums1 as one sorted array

# Note:
# The number of elements initialized in nums1 and nums2 are m and n respectively
# You may assume that nums1 has enough space (size that is equal to m+n) to hold
# addtional elements from nums2

# Example
nums1 = [1,2,3,0,0,0]
# m = 3

nums2 = [2,5,6]
# n = 3

# Output: [1,2,2,3,5,6]

msa = MergeSortedArray(nums1, nums2)
msa.solution()