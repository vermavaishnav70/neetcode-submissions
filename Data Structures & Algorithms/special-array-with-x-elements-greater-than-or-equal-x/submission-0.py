class Solution:
    def specialArray(self, nums: List[int]) -> int:
        def cnt(n):
            s = 0
            for i in nums:
                if i>=n:
                    s+=1
            return s
        l = 0
        r = len(nums)
        while(l<=r):
            mid = l+(r-l)//2
            count= cnt(mid)
            if count ==mid:
                return mid
            if count>mid:
                l=mid+1
            else:
                r=mid-1
        return -1