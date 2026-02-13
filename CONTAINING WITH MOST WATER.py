height = [1,8,6,2,5,4,8,3,7]



class Solution:
    def maxArea(self, height):
        l = 0
        r = len(height) - 1
        ans = 0

        while l < r:
            h = min(height[l], height[r])
            w = r - l
            ans = max(ans, h * w)

            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return ans



print(Solution().maxArea(height))
