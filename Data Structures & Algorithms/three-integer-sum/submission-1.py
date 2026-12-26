class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = []
        nums.sort()
        s_pt = 0 
        
        while s_pt < len(nums) - 2:
            if s_pt > 0 and nums[s_pt] == nums[s_pt - 1]:
                s_pt += 1
                continue

            left = s_pt + 1
            right = len(nums) - 1

            while left < right:
                total = nums[s_pt] + nums[left] + nums[right]
                if total == 0:
                    output.append([nums[s_pt], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1

            s_pt += 1

        return output
