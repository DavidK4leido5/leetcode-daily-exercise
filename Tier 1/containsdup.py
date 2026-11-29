class ContainsDup:
    def __init__(self, nums):
        self.nums = nums

    def hashmap(self):
        seen = {}
        for i, num in enumerate(self.nums):
            if num in seen:
                print(True)
                return
            seen[num] = i
        print(False)
    
    def bruteForce(self):
        for i in range(len(self.nums)):
            for j in range(i+1, len(self.nums)):
                if self.nums[i] == self.nums[j]:
                    print(True)
                    return
        print(False)



nums1 = [1,2,3,1]
nums2 = [1,2,3,4]
nums3 = [1,1,1,3,3,4,3,2,4,2]

cd1 = ContainsDup(nums1)
cd2 = ContainsDup(nums2)
cd3 = ContainsDup(nums3)

cd1.bruteForce()
cd2.bruteForce()
cd3.bruteForce()