class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = [0] * 9
        column = [0] * 9
        box = [0] * 9

        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val == ".":
                    continue
                mask = 1 << (int(val) - 1)
                if mask & row[i] or mask & column[j] or mask & box[(i // 3) * 3 + (j // 3)]:
                    return False
                row[i] |= mask
                column[j] |= mask
                box[(i // 3) * 3 + (j // 3)] |= mask
        return True