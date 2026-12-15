class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:

        left = 0
        freq = {}
        max_len = 0

        for right in range(len(nums)):

            num = nums[right]

            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1

            while freq[num] > k:

                lval = nums[left]
                freq[lval] -= 1

                if freq[lval] == 0:
                    del freq[lval]

                left += 1

            length = right - left + 1
            max_len = max(max_len, length)

        return max_len

        
