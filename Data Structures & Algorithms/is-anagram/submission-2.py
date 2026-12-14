from collections import defaultdict 
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        alphaCount = defaultdict(int)

        for word in s :
            alphaCount[word] += 1
        
        for word in t :
            alphaCount[word] -= 1
        
        for _, count in alphaCount.items():
            if count != 0:
                return False

        return True
        