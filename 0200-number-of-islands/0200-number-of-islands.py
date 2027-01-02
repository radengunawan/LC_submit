class DSU:
    def __init__ (self,N):
        self.parent = list(range(N))
        self.size = [1]*N
    
    def found(self, node):
        if self.parent[node] != node:
            self.parent[node] = self.found(self.parent[node])
        return self.parent[node]
    
    def unite(self, n1, n2):
        root_n1 = self.found(n1)
        root_n2 = self.found(n2)
        if root_n1 == root_n2:
            return False
        
        if self.size[root_n1] < self.size[root_n2]:
            root_n1, root_n2 = root_n2, root_n1
        
        self.size[root_n1] += self.size[root_n2]
        self.parent[root_n2] = root_n1

        return True

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        R, C = len(grid), len(grid[0])
        islands = 0
        explors = [(1,0), (0,1)]
        grupz = DSU(R*C) 

        for r in range(R):
            for c in range(C):
                if grid[r][c] == "1":
                    islands +=1
                    for dr, dc in explors:
                        nr = r + dr
                        nc = c + dc
                        if nr < R and nc < C and grid[nr][nc] == "1":
                            if grupz.unite(r*C+c, nr*C+nc):
                                islands -=1
        
        return islands


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna