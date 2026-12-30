class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}
        for s in arr:
            if s in freq:
                freq[s]+=1
            else:
                freq[s]=1
        # distinct=[]
        for s in arr:
            if freq[s]==1:
                # distinct.append(s)
                k-=1
            if k==0:
                return s
        # if k<=len(distinct):
        #     return distinct[k-1]
        return ""
