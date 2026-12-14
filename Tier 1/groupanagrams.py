class GroupAnagram:
    def __init__(self, strs):
        self.strs = strs
    
    def sortGroup(self):
        groups = {}

        for word in self.strs:
            key = ''.join(sorted(word))

            if key not in groups:
                groups[key] = []
            
            groups[key].append(word)

        print(list(groups.values()))

    def letterCountGroup(self):
        groups = {}

        for str in self.strs:
            count = [0] * 26 # [0,0,0,0,0,0.....]
            for letter in str:
                count[ord(letter) - ord('a')] += 1

            key = tuple(count)

            if key not in groups:
                groups[key] = []

            groups[key].append(str)
        
        answer = list(groups.values())
        print(answer)
        return answer


# Given an array of strings strs, group the anagrams together. You can return the answer in any order.
# Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

ga1 = GroupAnagram(strs)
ga1.sortGroup()