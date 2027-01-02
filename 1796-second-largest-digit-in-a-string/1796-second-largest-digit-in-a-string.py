class Solution:
    def secondHighest(self, s: str) -> int:
        first , second = -1*float('inf') ,-1*float('inf')
        for char in s:
            if char in "1234567890":
                print(char,' ',first, ' s ',second)
                if int(char) > first:
                    second = first
                    first = int(char)
                    
                elif int(char) > second and int(char) < first:
                    second = int(char)
        return second if second !=(-1*float('inf')) else -1