import heapq

class Node:
    def __init__(self,position,parent):
        self.position=position
        self.parent=parent
        self.g=0
        self.h=0
        self.f=0
    def __lt__(self, other):
        return self.f < other.f
    
def heuristic(a,b):
    return abs(a[0]-b[0])+abs(a[1]-b[1])

def add_to_open(open_list,neighbor):
    for node in open_list:
        if neighbor.position==node.position and neighbor.g>=node.g:
            return False
    return True

def a_start_algorithm(grid,start,goal):
    open_list=[]
    closed_list=set()
    start_node=Node(start)
    goal_node=Node(goal)
    heapq.heappush(open_list,start_node)
    while open_list:
        current_node=heapq.heappop(open_list)
        closed_list.add(current_node.position)
        if current_node.position==



grid = [
    [0, 1, 1, 1, 1, 1],
    [0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0]
]
start=(0,0)
goal=(5,5)
path=a_start_algorithm(grid,start,goal)
print("path : ",path)
