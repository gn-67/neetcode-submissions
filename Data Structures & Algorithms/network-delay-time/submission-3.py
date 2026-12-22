class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        #the minimum time is ther shortest path along the nodes

        #first lets create an adjacency map, we need to store the cost as well
        # node -> neighbor, cost

        adjMap = {i : [] for i in range(1, n+1)}

        for node, destination, cost in times:
            adjMap[node].append([destination, cost])


        
        #ok now we can utilize dijkstras to calculate the shortest possible path
        #in dijkstras, we process nodes on expansion, not generation
        #we also utilize a heap datastructure
        shortest = {}
        #we use this when we finalize nodes on the shortest path


        minHeap = [[0,k]]
        #we start at k, with cost 0
        # heapq.heappop(minHeap)
        # heapq.heappush(minHeap)


        while minHeap:
            cost, node = heapq.heappop(minHeap)

            if node in shortest:
                continue
                #we've used this node before
            #otherwise it is the next shortest path node since we are using a minheap, so we add it to shortest path
            shortest[node] = cost
            #now we explore neightbors

            for neighbor, ncost in adjMap[node]:
                if neighbor not in shortest:
                    heapq.heappush(minHeap, [cost + ncost, neighbor])
            
        if len(shortest) < n:
            return -1
        
        return max(list(shortest.values()))

            


        