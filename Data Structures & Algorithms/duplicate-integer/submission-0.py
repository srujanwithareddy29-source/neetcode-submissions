class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ans=[]
        if len(nums) != len(set(nums)):

            return True
        else:
            return False