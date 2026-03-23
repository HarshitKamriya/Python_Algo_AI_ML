from pyamaze import maze,agent,textLabel
from queue import PriorityQueue

def h(cell1,cell2):
    x1,y1 = cell1
    x2,y2 = cell2

    return abs(x1-x2)+abs(y1-y2)

def aStar(m):
    start = (m.rows,m.cols)   # from where we have to start 
    g_score = {cell:float('inf') for cell in m.grid}  # initially all have inf as g score
    g_score[start] = 0  # out starting point will have g score equalt to 0
    f_score = {cell:float('inf') for cell in m.grid}  # initially all have inf as f score
    f_score[start] = h(start,(1,1))  # h score it manhattan distance of starting point from 1,1


    open = PriorityQueue()
    open.put((h(start,(1,1)),h(start,(1,1)),start)) # our key is manhattan distance of starting point from 1,1 

    aPath = {}

    while not open.empty():
        currCell = open.get()[2]  # you will get starting point as current cell
        if currCell == (1,1):   # if your starting point is same  as destination go out of loop
            break
        for d in 'ESNW':
            if m.maze_map[currCell][d]==True:  # explore all four direction paths
                if d == 'E':
                    childCell = (currCell[0],currCell[1]+1)
                if d == 'W':
                    childCell = (currCell[0],currCell[1]-1)
                if d == 'N':
                    childCell = (currCell[0]-1,currCell[1])
                if d == 'S':
                    childCell = (currCell[0]+1,currCell[1])
                
                temp_g_score = g_score[currCell]+1   # you g_score will always be greate the previously computed 
                temp_f_score = temp_g_score+h(childCell,(1,1)) # your total score will be g score + h score

                if temp_f_score<f_score[childCell]:   # if your calculate f score is less than curr score then update it
                    g_score[childCell]= temp_g_score
                    f_score[childCell] = temp_f_score
                    open.put((temp_f_score,h(childCell,(1,1)),childCell))  # make it as new cell to iterate
                    aPath[childCell]= currCell  # store path to you cell

    fwdPath = {}
    cell = (1,1)
    while cell != start:
        fwdPath[aPath[cell]] = cell
        cell = aPath[cell]
    return fwdPath

if __name__ == '__main__':
    m =maze(5,5)
    m.CreateMaze() # create an random maze of m*m length
    path = aStar(m)

    a = agent(m,footprints = True) # inbuild library
    m.tracePath({a:path})
    l = textLabel(m,'A Start Path Length',len(path)+1)

    m.run()

        
                
                