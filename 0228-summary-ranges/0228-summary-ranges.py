class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        output=[]
        flag=0
        i=0
        while i<len(nums):
            output+=[str(nums[i])]
            flag=i
            while i<len(nums)-1 and nums[i]+1==nums[i+1]:
                i+=1
            if flag!=i:
                output[-1]+="->"+str(nums[i])
            i+=1
        return output
