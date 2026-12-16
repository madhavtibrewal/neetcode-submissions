class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        maxHeap = [-cnt for cnt in count.values()]
        heapq.heapify(maxHeap)
        q = deque()
        time = 0

        while maxHeap or q:
            time += 1

            if maxHeap:
                curr = heapq.heappop(maxHeap) + 1
                if curr < 0:
                    q.append((curr, time + n))
            else:
                time = q[0][1]
                heapq.heappush(maxHeap, q.popleft()[0])
            
            if q and time == q[0][1]:
                heapq.heappush(maxHeap, q.popleft()[0])

        return time