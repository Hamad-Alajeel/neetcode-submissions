class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lp, rp = 0, len(nums) - 1
        while lp <= rp:
            m = (lp + rp) // 2
            if nums[m] == target:
                return m
            # We are in the left sorted array
            if nums[lp] <= nums[m]:
                if nums[m] < target or nums[lp] > target:
                    lp = m + 1
                else:
                    rp = m - 1
            # We are in the right sorted array
            else:
                if nums[m] > target or nums[rp] < target:
                    rp = m - 1
                else:
                    lp = m + 1

        return -1