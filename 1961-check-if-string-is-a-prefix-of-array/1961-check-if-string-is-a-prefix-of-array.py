class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        ptr=0
        l=len(s)
        for p in words:
            r=len(p)
            
            if ptr+r <=l and p==s[ptr:ptr+r]:
                
                ptr+=r
            elif ptr==l:
                return True
            else:
                return False
        if ptr==l:
            return True
        return False