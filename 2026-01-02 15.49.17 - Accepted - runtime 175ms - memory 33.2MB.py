class Solution:
    def maximumScore(self, nums: List[int], s: str) -> int:
        import heapq
        n = len(nums)
        heap = []  # max heap (use negative values)
        ans = 0
        
        for i in range(n):
            heapq.heappush(heap, -nums[i])
            if s[i] == '1':
                ans += -heapq.heappop(heap)
        
        return ans