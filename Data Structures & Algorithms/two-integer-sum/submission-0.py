class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n=len(nums)
        hash_map={}
        for i in range(0,n):
            remaining_element=target-nums[i]
            if remaining_element in hash_map:
                return [hash_map[remaining_element],i]
            hash_map[nums[i]]=i
        