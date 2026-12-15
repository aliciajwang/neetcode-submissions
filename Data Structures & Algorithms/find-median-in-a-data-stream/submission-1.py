class MedianFinder:

    def __init__(self):
        self.maxh = [] #min heap
        self.minh = [] #max heap

    def addNum(self, num: int) -> None:

        if self.maxh and num > self.maxh[0]:
            heapq.heappush(self.maxh, num)
        else:
            heapq.heappush(self.minh, -num)

        if len(self.minh) > len(self.maxh) + 1:
            val = -1 * heapq.heappop(self.minh)
            heapq.heappush(self.maxh, val)
        if len(self.maxh) > len(self.minh) + 1:
            val = heapq.heappop(self.maxh)
            heapq.heappush(self.minh, -val)
            
                
    def findMedian(self) -> float:

        if len(self.maxh) < len(self.minh):
            return -1 * self.minh[0]
        elif len(self.maxh) > len(self.minh):
            return self.maxh[0]
        else:
            return float((self.maxh[0] + -1 * self.minh[0]) / 2.0)
      
  