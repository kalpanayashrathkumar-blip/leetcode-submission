class Solution(object):
    def twoSum(self, nums, target):
        mp = {}
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in mp :
                return i, mp[complement]
            else :
                mp[nums[i]] = i       



              