class NumFinder:
    def __init__(self):
        self.smallest = None
        self.largest = None

    def find(self, nums):
        values = list(nums)
        if not values:
            raise ValueError("At least one number is required")
        self.smallest = min(values)
        self.largest = max(values)
        return self.smallest, self.largest
