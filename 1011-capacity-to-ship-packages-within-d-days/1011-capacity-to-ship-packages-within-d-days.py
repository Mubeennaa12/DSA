class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        def canShip(capacity):
            day_count = 1
            current_weight = 0
            
            for weight in weights:
                if current_weight + weight > capacity:
                    day_count += 1
                    current_weight = 0
                current_weight += weight
            
            return day_count <= days
        
        left, right = max(weights), sum(weights)
        
        while left < right:
            mid = (left + right) // 2
            if canShip(mid):
                right = mid  # Try a smaller capacity
            else:
                left = mid + 1  # Increase capacity
        
        return left
