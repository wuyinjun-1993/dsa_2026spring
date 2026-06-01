from pythonds.graphs import PriorityQueue, Graph, Vertex



def dijkstra(aGraph,start):
    pq = PriorityQueue()
    start.setDistance(0)
    pq.buildHeap([(v.getDistance(),v)for v in aGraph])
    while not pq.isEmpty():
        currentVert = pq.delMin()
        for nextVert in currentVert.getConnections():
            newDist = currentVert.getDistance()\
                + currentVert.getWeight(nextVert)
            if newDist < nextVert.getDistance():
                nextVert.setDistance(newDist)
                nextVert.setPred(currentVert)
                pq.decreaseKey(nextVert,newDist)


import heapq

def dijkstra(aGraph, start):
    start.setDistance(0)
    pq = [(v.getDistance(), v) for v in aGraph]
    heapq.heapify(pq)

    while pq:
        currentDist, currentVert = heapq.heappop(pq)
        if currentDist > currentVert.getDistance():
            continue
        for nextVert in currentVert.getConnections():
            newDist = currentVert.getDistance()\
                + currentVert.getWeight(nextVert)
            if newDist < nextVert.getDistance():
                nextVert.setDistance(newDist)
                nextVert.setPred(currentVert)
                heapq.heappush(pq, (newDist, nextVert))