class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        the_map = {}
        for s in strs:
            key = "".join(sorted(s))
            if key not in the_map:
                the_map[key] = [s]
            else:
                the_map[key].append(s)
        
        return list(the_map.values())



