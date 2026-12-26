class DSU:
    def __init__(self, N):
        self.parent = list(range(N))
        self.size = [1]*N
    
    def find(self, node):
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]
    
    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return False
        
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a
        
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        return True

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        R, C = len(grid), len(grid[0])
        explors = [(1,0),(0,1)]
        grup = DSU(R*C)
        islands = 0

        for r in range(R):
            for c in range(C):
                if grid[r][c] == "1":
                    islands += 1
                    for dr, dc in explors:
                        nr, nc = r+dr, c+dc
                        if nr < R and nc < C and grid[nr][nc] == "1":
                            if grup.union(r*C + c, nr*C + nc):
                                islands -= 1
        
        return islands



        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna