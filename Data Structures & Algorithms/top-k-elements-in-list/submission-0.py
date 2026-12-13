class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        the_map = {}

        for n in nums:
            the_map[n] = the_map.get(n, 0) + 1
       
        kth = sorted(the_map, key=the_map.get, reverse=True)
        return kth[:k]
            
        