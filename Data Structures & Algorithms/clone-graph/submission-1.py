"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if not node:
            return None
        m = {}
        m[node] = Node(node.val)

        stack = [node]

        while stack:
            x = stack.pop()
            for y in x.neighbors:
                if y not in m:
                    m[y] = Node(y.val)
                    stack.append(y)
                m[x].neighbors.append(m[y])
        return m[node]




        # toret = {node: Node(node.val)}
        # stack = [node]

        # while stack:
        #     curr = stack.pop()
            
        #     for neighbor in curr.neighbors:
        #         if neighbor not in toret:
        #             toret[neighbor] = Node(neighbor.val)
        #             stack.append(neighbor)
        #         toret[curr].neighbors.append(toret[neighbor])
                
        # return toret[node]



        