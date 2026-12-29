# super intuitive, see the phrase "more than once" -> sets
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        # unique = set()
        # for x in nums:
        #     if x in unique:
        #         return True
        #     else:
        #         unique.add(x)
            
        # return False

        return not (len(nums)==len(set(nums)))
        