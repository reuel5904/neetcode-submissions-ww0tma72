class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxs = defaultdict(set)

        for r in range(9):
            for c in range(9):
                coord = (r // 3, c // 3)
                value = board[r][c]
                
                if value == '.':
                    continue
                
                if value in rows[r] or value in cols[c] or value in boxs[coord]:
                    return False

                rows[r].add(value)
                cols[c].add(value)
                boxs[coord].add(value)
            
        return True
        