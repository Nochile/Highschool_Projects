import sys
from heapq import heapify, heappush, heappop

#greedy approach, find minimum distance from starting node
#Using dictionaries
def dijkstra(graph, src, dest):
    inf = sys.maxsize
    #cost set to infinite, pred = predecessors
    #dictionaries of dictionaries
    node_data = {
        'A':{'cost':inf,'pred':[]},
        'B':{'cost':inf,'pred':[]},
        'C':{'cost':inf,'pred':[]}, 
        'D':{'cost':inf,'pred':[]}, 
        'E':{'cost':inf,'pred':[]}, 
        'F':{'cost':inf,'pred':[]}
        }
    node_data[src]['cost'] = 0  #assign start/src as cost 0
    visited = []
    temp = src  #source in this case is A
    for i in range(5):  #A B C D E F in node_data
        if temp not in visited:
            visited.append(temp)    #so don't backtrack
            min_heap = []   #used to compare neighbour cost
            for j in graph[temp]:   #looking thru all neighbors in graph
                if j not in visited:    #so don't go back to previously visited
                    cost = node_data[temp]['cost'] + graph[temp][j] #calc cost to get to previous letter + cost to get to current letter
                    if cost < node_data[j]['cost']: #if cost calculated is less than cost alr set (initially infinity) then swap
                        node_data[j]['cost'] = cost
                        node_data[j]['pred'] = node_data[temp]['pred'] + list(temp) #list its predecessors
                    heappush(min_heap,(node_data[j]['cost'],j)) #insert elements mentioned in arg into min_heap (i.e. push '(4, 'C')')
        heapify(min_heap) #smallest element gets pushed to index position 0
        temp = min_heap[0][1] #becomes the new temporary variable to continue the path AND THEN GO BACK INTO THE LOOP
    print("Shortest Distance:" + str(node_data[dest]['cost']))
    print("Shortest Path:" + str(node_data[dest]['pred'] + list(dest)))

if __name__ == "__main__":
    graph = {
        'A':{'B':2, 'C':4},
        'B':{'A':2, 'C':3, 'D':8},
        'C':{'A':4,'B':3,'E':5,'D':2},
        'D':{'B':8,'C':2,'E':11,'F':22},
        'E':{'C':5,'D':11,'F':1},
        'F':{'D':22,'E':1}
    }
    
    source = 'A'
    destination = 'F'
    dijkstra(graph, source, destination)