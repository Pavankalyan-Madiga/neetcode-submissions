class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = set()

        for i in range(n):
            hashSet = set()

            for j in range(i + 1, n):
                third = -(nums[i] + nums[j])

                if third in hashSet:
                    temp = [nums[i], nums[j], third]
                    temp.sort()
                    ans.add(tuple(temp))

                hashSet.add(nums[j])

        result = []

        for triplet in ans:
            result.append(list(triplet))

        return result

        