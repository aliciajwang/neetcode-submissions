class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        the_map = {}
        for x in nums:
            the_map[x] = the_map.get(x,0) +1

        kth = sorted(the_map, key=the_map.get, reverse=True)
        return kth[:k]
            
        