class IsSubSequence:
    def __init__(self, s, t):
        self.s = s
        self.t = t

    def solution(self):
        if len(self.s) <= 0 or len(self.t) <= 0:
            print(False)
            return False

        point_t = point_s = 0
        while point_t < len(self.t):
            if point_s >= len(self.s):
                print(True)
                return True
            
            if self.t[point_t].lower() != self.s[point_s].lower():
                point_t += 1
            else:
                point_t += 1
                point_s += 1

        print(False)
        return False

    def cleanSolution(self):
        i = j = 0

        while i < len(s) and j < len(t):
            if self.s[i] == self.t[j]:
                i += 1
            j += 1

        print(i == len(s))
        return i == len(s)

# Given two strings s and t, return true if s isa a subsequence of t, or false otherwise.

# A subsequence of a string is a new string that is formed from te original string by deleting some (can be none)
# of the characters without disturbing the relative positions of the remaining characters.

# i.e. "ace" is a subsequence of "abcde" while "aec" is not.

# Example
# Output: true

s = "axc"
t = "ahxcdd"

x = IsSubSequence(s, t)
x.cleanSolution()