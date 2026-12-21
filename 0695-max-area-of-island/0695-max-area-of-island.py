class Solution(object):
    def maxAreaOfIsland(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        row ,col = len(grid),len(grid[0])
        def dfs(r,c):
            if -1 in (r,c) or c==col or r==row or grid[r][c]==0:
                return 0
            grid[r][c]=0
            return (1+dfs(r-1,c)+dfs(r,c-1)+dfs(r+1,c)+dfs(r,c+1))
        ans=0
        for i in range(row):
            for j in range(col):
                if grid[i][j]==1:
                    ans=max(ans,dfs(i,j))
        return ans        