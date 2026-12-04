class FindTheIndexOfTheFirstOccurenceInTheString:
    def __init__(self, haystack, needle):
        self.haystack = haystack
        self.needle = needle
    
    def solution(self):
        if len(needle) == 0:
            return 0

        for i in range(len(self.haystack) - len(self.needle) + 1):
            if self.haystack[i] == self.needle[0]:
                match = True
                for j in range(len(self.needle)):
                    if haystack[i + j] != needle[j]:
                        match = False
                        break
                
                if match:
                    print(i)
                    return i

        return -1
        
    def pythonicsolution(self):
        for i in range(len(haystack) - len(needle) + 1):
            if haystack[i : i + len(needle)] == needle:
                return i
        return -1


# Implement strStr().

# Return the index of the first occurence of needle in haystack or -1
# if nedle is not part of haystack

# Clarification
# WhAT should we return when needle is an empty string? This is a great
# Question to ask during na interview

# For the purpose of this problem, we will return 0 when needle is an
# empty string. This is consistent to C's strstr() and Java indexOf()

# Example: 
# Output: 2

haystack = "hello"
needle = "ll"

s = FindTheIndexOfTheFirstOccurenceInTheString(haystack, needle)
s.solution()