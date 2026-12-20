class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        queue = collections.deque()
        out = []
        l, r = 0, 0
        while r != len(nums):
            while queue and nums[r] > nums[queue[-1]]:
                queue.pop()

            queue.append(r)

            if queue[0] < l:
                queue.popleft()
            
            if (r+1)//k >= 1:
                l += 1
                out.append(nums[queue[0]])
            r+=1
        return out

            

            

        

        
                

            
            


        