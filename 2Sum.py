def twoSum(nums: list[int], target: int) -> list[int]:
    # Stores the number as key and its index as value
    seen = {}
    
    for i, num in enumerate(nums):
        complement = target - num
        # Check if the required complement is already seen
        if complement in seen:
            return [seen[complement], i]
        # Keep track of the current number and its index
        seen[num] = i
    return []
