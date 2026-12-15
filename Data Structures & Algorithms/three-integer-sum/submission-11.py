class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        # nums[i] = -(nums[j] + nums[k])
        for i in range(len(nums)):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            j = i + 1
            k = len(nums) - 1
            while j < k:

                s = (nums[j] + nums[k]) * -1
                if (s == nums[i]):
                    res.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1

                    while nums[j] == nums[j - 1] and j < k:
                        j += 1
                elif s > nums[i]:
                    j += 1
                else:
                    k -= 1
        return res


                

        