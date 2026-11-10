class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        submat=[[] for _ in range(9)]

        for i,row in enumerate(board):

            j=(i//3) * 3
            submat[j].extend([x for x in row[0:3]if x != "."])
            submat[j+1].extend([x for x in row[3:6]if x != "."])
            submat[j+2].extend([x for x in row[6:9]if x != "."])

            filt=[x for x in row if x != "."]
            if len(filt) != len(set(filt)):
                return False

        for col in zip(*board):
            filt=[x for x in col if x != "."]
            if len(filt) != len(set(filt)):
                return False

        for s in submat:
            if len(s) != len(set(s)):
                return False 

        return True
        


        