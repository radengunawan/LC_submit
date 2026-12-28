class DSU:
    def __init__(self,N):
        self.parent = list(range(N))
        self.size = [1]*N

    def find (self,node):
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]
    
    def union (self, node1, node2):
        root_1 = self.find(node1)
        root_2 = self.find(node2)

        if root_1 == root_2:
            return False
        
        if self.size[root_1] < self.size[root_2]:
            root_1, root_2 = root_2, root_1
        
        self.parent[root_2] = root_1
        self.size[root_1] += self.size[root_2]

        return True

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        R,C = len(grid), len(grid[0])
        islands = 0
        grup = DSU(R*C)
        directions = [(1,0), (0,1)]

        for r in range(R):
            for c in range(C):
                if grid[r][c] == "1":
                    islands +=1
                    for dr, dc in directions:
                        nr = r+dr
                        nc = c+dc
                        if nr < R and nc < C and grid[nr][nc] == "1":
                            if grup.union(r*C + c, nr*C + nc):
                                islands -=1
        return islands

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna