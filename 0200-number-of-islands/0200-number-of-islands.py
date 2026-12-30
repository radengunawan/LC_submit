class DSU:
    def __init__(self,N):
        self.parent = list(range(N))
        self.size = [1]*N
    
    def find(self,node):
        if node != self.parent[node]:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]
    
    def unite(self, a, b):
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
        # First all separated islands if cell is "1"
        # if one cell with "1" is adjacent, we unite, 
        # so number of islands is removed by 1
        # cell by cell operation
        # direction: down and right only, can 4 but wasting
        R, C = len(grid), len(grid[0])
        islands = 0
        explores = [(1,0), (0,1), (-1,0), (0,-1)]
        grup = DSU(R*C)

        for r in range(R):
            for c in range(C):
                if grid[r][c] == "1":
                    islands +=1
                    # unite with neighbor
                    for dr, dc in explores:
                        nr, nc = r+dr, c+dc
                        if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == "1":
                            if grup.unite(r*C + c, nr*C + nc):
                                islands -=1
        
        return islands

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna