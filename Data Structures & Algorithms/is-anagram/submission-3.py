'''
Date: 12/29/2026
Completion Time: 12:41
'''

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        sDict = {}
        tDict = {}

        for i in s:
            sDict[i] = sDict.get(i, 0) + 1
        
        for j in t:
            tDict[j] = tDict.get(j, 0) + 1

        for c in sDict:
            if c not in tDict or sDict[c] != tDict[c]:
                return False

        return True