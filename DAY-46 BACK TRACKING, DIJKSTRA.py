# DEPTH FIRST SEARCH USING BACK TRACKING

'''def dfs(graph,node,visited):
    print("Visiting:",node)
    visited.add(node)
    for adj in graph[node]:
        if adj not in visited:
            dfs(graph,adj,visited)
    print("Backtraking from:",node)
graph={}
n=int(input("enter number of vertices:"))
for i in range(n):
    u,v=input("enter vertex and edge:(u,v):").split()
    if u not in graph:
        graph[u]=[]
    if v not in graph:
        graph[v]=[]
    graph[u].append(v)
    graph[v].append(u)
start=input("enter the starting node:")
visited=set()
dfs(graph,start,visited)'''


'''OUT PUT:
enter number of vertices:7
enter vertex and edge:(u,v):a b
enter vertex and edge:(u,v):a c
enter vertex and edge:(u,v):b d
enter vertex and edge:(u,v):b e
enter vertex and edge:(u,v):c f
enter vertex and edge:(u,v):e g
enter vertex and edge:(u,v):f g
enter the starting node:a
Visiting: a
Visiting: b
Visiting: d
Backtraking from: d
Visiting: e
Visiting: g
Visiting: f
Visiting: c
Backtraking from: c
Backtraking from: f
Backtraking from: g
Backtraking from: e
Backtraking from: b
Backtraking from: a'''

#write a code dijkstra
 
import heapq
def dijkstra(graph,start):
    dist={node:float('inf') for node in graph}
    dist[start]=0
    pq=[(0,start)]
    while pq:
        curr_dist, node=heapq.heappop(pq)
        if curr_dist>dist[node]:
            continue
        for adj,weight in graph[node]:
            distance=curr_dist+weight
            if distance<dist[adj]:
                dist[adj]=distance
                heapq.heappush(pq,(distance,adj))
    return dist
graph={}
n=int(input("enter number of vertics:"))
for i in range(n):
    u,v,w=input("enter vertex and edge:(u,v,w):").split()
    w=int(w)
    if u not in graph:
        graph[u]=[]
    if v not in graph:
        graph[v]=[]
    graph[u].append((v,w))
    graph[v].append((u,w))
start=input("enter the starting node:")
result=dijkstra(graph,start)
print("\n shortest distance from",start)
for node in result:
    print(node,":",result[node])


'''OUT PUT:  
enter number of vertics:6
enter vertex and edge:(u,v,w):a b 1
enter vertex and edge:(u,v,w):a c 2
enter vertex and edge:(u,v,w):b d 3
enter vertex and edge:(u,v,w):b e 4
enter vertex and edge:(u,v,w):c f 5
enter vertex and edge:(u,v,w):e g 6
enter the starting node:a

 shortest distance from a
a : 0
b : 1
c : 2
d : 4
e : 5
f : 7
g : 11'''