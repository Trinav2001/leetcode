class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int], k1: int, k2: int) -> int:
        freq = defaultdict(int)

        k = k1 + k2

        for i in range(len(nums1)):
            diff = abs(nums1[i] - nums2[i])
            freq[diff] += 1

        pq = [-d for d in freq]
        heapq.heapify(pq)

        while k > 0 and pq:
            largest_diff = -heapq.heappop(pq)
            
            next_largest = -pq[0] if pq else 0
            
            group_count = freq[largest_diff]
            cost = (largest_diff - next_largest) * group_count

            if k >= cost:
                freq[largest_diff] = 0
                freq[next_largest] += group_count
                k -= cost
            
            else:
                full_steps = k // group_count
                remaining = k % group_count

                new_diff = largest_diff - full_steps
                freq[largest_diff] = 0

                freq[new_diff] += group_count - remaining
                freq[new_diff - 1] += remaining

                k = 0
                          
        
        res = 0

        for diff, count in freq.items():
            res += diff * diff * count

        return res

        


        