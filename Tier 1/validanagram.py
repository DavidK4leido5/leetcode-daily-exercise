class ValidAnagram:
    def __init__(self, s, t):
        self.s = s
        self.t = t

    def compare2Maps(self):
        if len(self.s) != len(self.t):
            print(False)
            return
            
        ssMap = {}
        ttMap = {}

        for ss in self.s:
            if ss in ssMap:
                ssMap[ss] = ssMap[ss] + 1
            else:
                ssMap[ss] = 1
        for tt in self.t:
            if tt in ttMap:
                ttMap[tt] = ttMap[tt] + 1
            else:
                ttMap[tt] = 1
        
        if ssMap == ttMap:
            print(True)
            return
        
        print(False)

    def letterCounter(self):
        if len(self.s) != len(self.t):
            print(False)
            return

        letterMap = {}

        for ss in self.s:
            if ss in letterMap:
                letterMap[ss] = letterMap[ss] + 1
            else:
                letterMap[ss] = 1

        for tt in self.t:
            if tt not in letterMap:
                print(False)
                return
            
            if letterMap[tt] == 0:
                print(False)
                return

            letterMap[tt] = letterMap[tt] - 1

        print(True)
            



s1 = "anagram"
t1 = "nagaram"
# Output: True

s2 = "rat"
t2 = "car"
# Output: False

va1 = ValidAnagram(s1, t1)
va2 = ValidAnagram(s2, t2)

va1.compare2Maps()
va2.compare2Maps()
va1.letterCounter()
va2.letterCounter()