class Solution:
    def solve_NQueens(self, n:int)->list[list[str]]:
        col=set()
        posDiag=set() #r+c
        negDiag=set() #r-c

        res=[]
        board=[["."]*n for i in range(n)]

        def backTrack(r):
            if r==n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return
            for c in range(n):
                if c in col or (r+c) in posDiag or (r-c) in negDiag:
                    continue
                
                #choose
                col.add(c)
                posDiag.add(r+c)
                negDiag.add(r-c)
                board[r][c] = "Q"

                #explore
                backTrack(r + 1)

                #un-choose(backtrack)
                col.remove(c)
                posDiag.remove(r+c)
                negDiag.remove(r-c)
                board[r][c] = "."

        backTrack(0)
        return res
num = int(input("Enter the size: "))
solution = Solution()
results = solution.solve_NQueens(num)

for i, board in enumerate(results, 1):
    print(f"\nSolution {i}:")
    for row in board:
        print(row)
            
