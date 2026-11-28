class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = collections.defaultdict(set)
        rows = collections.defaultdict(set)
        squares = collections.defaultdict(set)

        for r in range(9):
            for c in range(9):
                num = board[r][c]
                if board[r][c] == ".":
                    continue
                square_index = (r // 3) * 3 + (c // 3)
                if ( board[r][c] in rows[r] or 
                     board[r][c] in cols[c] or
                     board[r][c] in squares[square_index]

                    ):
                    return False
                cols[c].add(num)
                rows[r].add(num)
                squares[square_index].add(num)
        
        return True
        