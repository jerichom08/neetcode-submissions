'''
Date: 12/29/2026
Completion Time: 23:11
'''

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) <= 1:
            return [strs]

        res = defaultdict(list)
        for str in strs:
            count = [0] * 26
            for c in str:
                count[ord(c) - ord('a')] += 1
            res[tuple(count)].append(str)


        return list(res.values())

'''
- input: one or no strings, output: return hash with single string or empty hash

PLAN
- create a dictionary
- iterate through strings
- create a fixed array of 26 zeroes, reset for every loop
- use unicodes to idenitfy frequency of each character in the string
- input into dictionary using array as the key and string as the value
- return dictionary result
'''