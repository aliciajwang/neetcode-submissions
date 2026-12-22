class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        
        m = {i: [] for i in range(numCourses)}
        visited = set()

        for a,b in prerequisites:
            m[a].append(b)
        
        def dfs(n):
            if n in visited:
                return False
            if m[n] == []:
                return True

            visited.add(n)
            for x in m[n]:
                if not dfs(x):
                    return False
            visited.remove(n)
            m[n] = []
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True

        

