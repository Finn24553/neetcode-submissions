class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for po1 in range(len(numbers)):
            Bot = po1 + 1
            Top = len(numbers) - 1
            needed = target - numbers[po1]

            while Bot <= Top: 
                Mid = (Bot + Top) // 2
                
                if numbers[Mid] == needed:
                    return [po1 + 1, Mid + 1]
                elif numbers[Mid] < needed:
                    Bot = Mid + 1
                else:
                    Top = Mid - 1
