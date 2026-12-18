class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        m = {}
        for s in strs:

            x = "".join(sorted(s))

            if x not in m:
                m[x] = [s]
            else:
                m[x].append(s)

        return list(m.values())
            
        



        