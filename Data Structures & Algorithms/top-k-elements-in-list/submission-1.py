'''
Date: 12/29/2026
Completion Time: 15:45
'''

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        
        freq = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))

        
        return list(freq)[:k]

'''
PLAN
- create a dictionary that tracks frequency of each integer
- use a lambda function to sort dictionary by values in descending order
- return first k keys in dictionary
'''