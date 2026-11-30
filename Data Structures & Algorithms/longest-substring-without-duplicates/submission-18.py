class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        SetOfSeen=set()
        left=0
        right=0
        result=0
        for i,c in enumerate(s):
            while c in SetOfSeen:
                
                SetOfSeen.remove(s[left])
                left=left+1
                
            
            SetOfSeen.add(c)
            right=right+1
            result =max(result,(i-left+1))
        return result


        
