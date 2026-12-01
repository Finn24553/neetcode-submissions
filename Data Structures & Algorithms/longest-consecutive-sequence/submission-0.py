class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
            
        lseq = []
        cseq = []

        nums.sort()
        for x in nums:
            if not cseq:
                cseq.append(x)
                continue
            
            if cseq[-1] == (x - 1):
                cseq.append(x)
            elif cseq[-1] == x:
                # Si está repetido, simplemente lo ignoramos
                continue
            else:
                if len(lseq) < len(cseq):
                    lseq = cseq
                cseq = [x]  # Reiniciamos la secuencia CON el número actual

        # Revisión final por si la secuencia más larga quedó al final
        if len(lseq) < len(cseq):
            lseq = cseq

        return len(lseq)
