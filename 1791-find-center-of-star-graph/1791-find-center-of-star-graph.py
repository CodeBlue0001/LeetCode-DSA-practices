class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        center=edges[0]
        for nodes in edges[:2]:
            center=set(center)&set(nodes)
        
        return list(center)[0]