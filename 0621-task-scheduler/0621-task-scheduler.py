import heapq
from collections import deque, defaultdict


class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        """
        1. Compute the frequency of each task in tasks
        2. Create a max heap of task frequencies
        3. Create a queue tracking (count, idle time where can be used)
        4. Check if the first item in the queue can be used (pop, decrement count, and add back to heap)
        """

        count = defaultdict(int)
        for task in tasks:
            count[task] += 1

        max_heap = [-count[task] for task in count]
        heapq.heapify(max_heap)

        time = 0 # amount of time elapsed
        q = deque() # stores (-count, idle_time)

        while max_heap or q:
            time += 1

            # all tasks in the queue, meaning we can fast-forward to the first item
            if not max_heap:
                time = q[0][1]
            else:
                neg_count = heapq.heappop(max_heap)
                if neg_count + 1 < 0:
                    q.append((neg_count + 1, time + n)) # add 1 to decrement because count is negative
                
            # check if items in the q are ready to be used
            if q and q[0][1] == time:
                heapq.heappush(max_heap, q.popleft()[0])

        return time
