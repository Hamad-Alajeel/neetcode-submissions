class Solution:
    def findMin(self, nums: List[int]) -> int:
        lp, rp = 0, len(nums)-1
        while nums[lp] >= nums[rp] and lp < rp:
            if nums[lp] >= nums[rp]:
                lp += 1
        return nums[lp]