class Solution:
    def replaceDigits(self, s: str) -> str:
        ans=""
        for i in range(1,len(s),2):
            print(s[i],s[i-1],ord(s[i-1]))
            ans+=s[i-1]
            char=chr(ord(s[i-1])+int(s[i]))
            ans+=char
        if len(s)%2==1:
            ans+=s[-1]
        
        return ans