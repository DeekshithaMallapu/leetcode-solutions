class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        operations = 0

        while nums != sorted(nums):
            min_sum = float('inf')
            index = 0

            for i in range(len(nums) - 1):
                if nums[i] + nums[i + 1] < min_sum:
                    min_sum = nums[i] + nums[i + 1]
                    index = i

            nums[index] = min_sum
            nums.pop(index + 1)

            operations += 1

        return operations       