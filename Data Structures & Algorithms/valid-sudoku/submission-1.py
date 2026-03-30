class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxs = defaultdict(set)

        for i in range(9):
            for j in range(9):
                value = board[i][j]
                coords = (i // 3, j // 3)

                if value == '.':
                    continue
                
                if value in rows[i] or value in cols[j] or value in boxs[coords]:
                    return False
                
                rows[i].add(value)
                cols[j].add(value)
                boxs[coords].add(value)

        return True