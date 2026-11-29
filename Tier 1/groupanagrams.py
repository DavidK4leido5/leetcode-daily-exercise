class GroupAnagram:
    def __init__(self, strs):
        self.strs = strs
    
    def sortGroup(self):
        groups = {}

        for str in self.strs:
            key = "".join(sorted(str))

            if key not in groups:
                groups[key] = []
            
            groups[key].append(str)

        print(list(groups.values()))

    def letterCountGroup(self):
        groups = {}

        for str in self.strs:
            count = [0] * 26
            for letter in str:
                count[ord(letter) - ord('a')] += 1

            key = tuple(count)

            if key not in groups:
                groups[key] = []

            groups[key].append(word)
        
        return list(groups.values())

    
strs1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
strs2 = [""]
strs3 = ["a"]

ga1 = GroupAnagram(strs1)
ga2 = GroupAnagram(strs2)
ga3 = GroupAnagram(strs3)

ga1.letterCounter()
ga2.letterCounter()
ga3.letterCounter()