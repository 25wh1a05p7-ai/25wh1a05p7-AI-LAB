from collections import deque
maze=[
    ['S',0,1,0,0],
    [0,0,1,0,1],
    [1,0,0,0,0],
    [1,1,1,0,1],
    [0,0,0,0,'G']
]
rows=len(maze)
cols=len(maze[0])

start=(0,0)
goal=(4,4)

directions=[(-1,0),(1,0),(0,-1),(0,1)]

#conversion to graph
graph={}

for row in range(rows):
    for col in range(cols):
        if maze[row][col]!=1:
           position=(row,col)
           graph[position]=[]

           for direction in directions:
               dr=direction[0]
               dc=direction[1]
               new_row=row+dr
               new_col=col+dc

               if new_row>=0 and new_row<rows and new_col>=0 and new_col<cols:
                  if maze[new_row][new_col]!=1:
                     neighbour=(new_row,new_col)
                     graph[position].append(neighbour)

#BFS

queue=deque()
queue.append((start, [start]))
visited =[start]
while queue:
    position,path=queue.popleft()
    if position==goal:
        print("BFS Path:",path)
        print("Number of steps:",len(path)-1)
        break
    for neighbour in graph[position]:
        if neighbour not in visited:
            visited.append(neighbour)
            new_path=path+[neighbour]
            queue.append((neighbour, new_path))
else:
    print("No path found")

           
