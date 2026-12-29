class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
        
        d1 = {}
        d2 = {}
        for c in s:
            d1[c] = d1.get(c, 0) + 1
        for c in t:
            d2[c] = d2.get(c, 0) + 1

        for value in d1:
            if value not in d2 or d1[value] != d2[value]:
                return False

        return True