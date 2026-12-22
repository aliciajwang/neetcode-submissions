class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        m = {i: [] for i in range(n)}
        for a,b in edges:
            m[a].append(b)
            m[b].append(a)

        visited = set()
        count = 0
        for i in range(n):
            if i not in visited:
                count += 1
                stack = [i]
                visited.add(i)
                while stack:
                    x = stack.pop()
                    for neigh in m[x]:
                        if neigh not in visited:
                            visited.add(neigh)
                            stack.append(neigh)
        return count
