class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        m={}
        for i,n in enumerate(nums):
            m[n]=i
        print(m)
        for op in operations:
            pos=m[op[0]]
            m[op[1]]=pos
            m.pop(op[0],pos)
        print(m)
        for value,key in m.items():
            nums[key]=value
        return nums