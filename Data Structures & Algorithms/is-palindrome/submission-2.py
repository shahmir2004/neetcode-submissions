class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstring=""
        for i in range(len(s)):
            if(s[i].isalnum()):
                newstring=newstring+s[i].lower()
        return str(newstring)[::-1]==str(newstring)