class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for s in strs:
            str = ''.join(sorted(s))
            res[str].append(s)
        return list(res.values())