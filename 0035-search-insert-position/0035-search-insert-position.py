class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        i=0
        j=len(nums)-1
        mid=(i+j)//2
        if target>nums[-1]:
            return j+1
        while i<j: 
            mid=(i+j)//2
     
            if nums[mid]>target:
                j=mid
            elif nums[mid]<target:
                i=mid+1
            elif nums[mid]==target:
                return mid
            else:
                i+=1
        return i