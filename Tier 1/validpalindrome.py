class ValidPalindrome:
    def __init__(self, s):
        self.s = s

    def solution1(self):
        filtered_s = ""
        for s in self.s:
            if s.isalnum():
                filtered_s += s.lower()

        if filtered_s == filtered_s[::-1]:
            print(True)
            return

        print(False)

    # Two Pointers L R
    def solution2(self):
        l, r = 0, len(self.s) - 1

        while l < r:
            while l < r and not self.__utilfnAlphaNum(self.s[l]):
                l += 1

            while r > l and not self.__utilfnAlphaNum(self.s[r]):
                r -= 1

            if self.s[l].lower() != self.s[r].lower():
                print(False)
                return

            r -= 1
            l += 1
            
        print(True)

    def solution3(self):
        s=self.s.lower()
        sc=' ,@:.&*#$%"!?_-+=/|{[]}():;><^`\~'
        for i in sc:
            s=s.replace(i,'')
        s=s.replace("'",'')
        if s==s[::-1]:
            print(True)
            return True
            
        print(False)
        return False
            
    
    def __utilfnAlphaNum(self, s):
        return (ord('A') <= ord(s) <= ord('Z') or ord('a') <= ord(s) <= ord('z') or ord('0') <= ord(s) <= ord('9'))



# Given a string s, determine if it is a palindrome, considering only alphanumeric characters and ignoring cases.

# Example 1:
# Output: True
s1 = "A man, a plan, a canal: Panama"
s2 = "sdasdasd"

vp = ValidPalindrome(s1)
vp.solution3()