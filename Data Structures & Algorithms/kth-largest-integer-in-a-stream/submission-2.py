class KthLargest:

    def __init__(self, k: int, nums: List[int]):
            self.k = k 
            self.nums = nums 

    def add(self, val: int) -> int:

        self.nums.append(val)
        self.nums.sort() 

        if len(self.nums) < self.k: 
            return self.nums[-1]

        return self.nums[-(self.k)]


