class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        balance = 0

        # for i in range(len(nums)):
        #     balance = target - nums[i]
        #     for j in range (len(nums)-1, i, -1):
        #         if nums[j] == balance:
        #             return [i,j]
        # return []  
        # super inefficient


        # remember dictionary lookup time is O(1)
        # enumerate is a good function which gives out the list items as index, item

        seen = {}

        for i, num in enumerate(nums):
            if (target - num) in seen:
                return [ seen[target-num], i]
            else:
                seen[num] = i