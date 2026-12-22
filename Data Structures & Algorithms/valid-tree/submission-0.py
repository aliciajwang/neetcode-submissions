class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        if len(edges) != n-1:
            return False

        m ={i:[] for i in range(n)}

        for a,b in edges:
            m[a].append(b)
            m[b].append(a)
        stack = [0]
        visited = {0}

        while stack:
            x = stack.pop()
            for neigh in m[x]:
                if neigh not in visited:
                    stack.append(neigh)
                    visited.add(neigh)

        return len(visited) == n

            

