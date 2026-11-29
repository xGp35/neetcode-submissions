class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal_idx = len(nums) - 1

        for i in range(len(nums) - 1, -1, -1):
            if goal_idx <= i + nums[i]:
                goal_idx = i
        
        return True if goal_idx == 0 else False