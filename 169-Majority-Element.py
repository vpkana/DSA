class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count=0
        ans=0
        for i in nums:
            if count == 0:
                ans=i
                count=1
            else:
                if i==ans:
                    count+=1
                else:
                    count-=1
        return ans
            