class Solution(object):
    def subarraySum(self, nums, k):
        count = 0
        current_sum = 0
        hashmap = {0:1}
        for i in range(len(nums)):
            current_sum = current_sum + nums[i]
            count += hashmap.get(current_sum - k,0)
            hashmap[current_sum] = hashmap.get(current_sum, 0) + 1

        return count            
        