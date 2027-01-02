class Solution:
    def secondHighest(self, s: str) -> int:
        first , second = -1*float('inf') ,-1*float('inf')
        for char in s:
            if ord(char) >= 48 and ord(char) <=58:
                n = int(char)
                if n > first:
                    second = first
                    first = n
                    
                elif n > second and n < first:
                    second = n
        return second if second !=(-1*float('inf')) else -1