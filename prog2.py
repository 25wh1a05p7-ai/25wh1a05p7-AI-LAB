graph={
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}
rewards={
    'A':10,
    'B':2,
    'C':9,
    'D':12,
    'E':4,
    'F':3
}

start='A'

def dfs(graph, rewards, start):
    stack = []
    stack.append(start)

    visited=set()
    total_rewards=0

    while stack:

        node=stack.pop()

        if node not in visited:
            visited.add(node)
            total_rewards += rewards[node]

            for neighbour in graph[node]:
                if neighbour not in visited:
                    stack.append(neighbour)
                
    return total_rewards

print("Graph:", graph)
total=dfs(graph,rewards,start)
print("Total rewards collected:", total)