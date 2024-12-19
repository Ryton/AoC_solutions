
from helperfunctions import * ## all related imports done there.

year= 2024
day = 15 # change this!
inputtype  = "P" # D(emo) or P(ersonal)
submit = "none" #"a" , "b", "none"
##### helperfuntions for this day

################################################### begin of today's solution ###################################################
def load_data(inputtype="D"): #["D","P"]
    demodata = """##########
#..O..O.O#
#......O.#
#.OO..O.O#
#..O@..O.#
#O#..O...#
#O..O..O.#
#.OO.O.OO#
#....O...#
##########

<vv>^<v^>v>^vv^v>v<>v^v<v<^vv<<<^><<><>>v<vvv<>^v^>^<<<><<v<<<v^vv^v>^
vvv<<^>^v^^><<>>><>^<<><^vv^^<>vvv<>><^^v>^>vv<>v<<<<v<^v>^<^^>>>^<v<v
><>vv>v^v^<>><>>>><^^>vv>v<^^^>>v^v^<^^>v^^>v^<^v>v<>>v^v^<v>v^^<^^vv<
<<v<^>>^^^^>>>v^<>vvv^><v<<<>^^^vv^<vvv>^>v<^^^^v<>^>vvvv><>>v^<<^^^^^
^><^><>>><>^^<<^^v>>><^<v>^<vv>>v>>>^v><>^v><<<<v>>v<v<v>vvv>^<><<>^><
^>><>^v<><^vvv<^^<><v<<<<<><^v<<<><<<^^<v<^^^><^>>^<v^><<<^>>^v<v^v<v^
>^>>^v>vv>^<<^v<>><<><<v<<v><>v<^vv<<<>^^v^>^^>>><<^v>>v^v><^^>>^<>vv^
<><^^>^^^<><vvvvv^v<v<<>^v<v>v<<^><<><<><<<^^<<<^<<>><<><^^^>^^<>^>v<>
^^>vv<^v^v<vv>^<><v<^v>^^^>>>^^vvv^>vvv<>>>^<^>>>>>^<<^v>^vvv<>^<><<v>
v^^>>><<^^<>>^v^<v^vv<>v^<<>^<^v^v><^<<<><<^<v><v<>vv>>v><v^<vv<>v^<<^"""

    if inputtype =="D":
        data = demodata # personaldata
        #print("demo input ")
    else:
        personaldata = get_data(year= year,day = day)
        data = personaldata # 
        #print("personal input ")
    return data

def  parse(data=0):
    txtlist = []
    commandlist = []
    
    gridpart = True
    for n,line in enumerate(data.splitlines()):

        if gridpart and len(line)>0:
            txtlist.append([l for l in line])
        else:
            gridpart = False
            if len(line)>0:
                commandlist.extend(*line.split())

    startgrid = np.array(txtlist)
    print("startgrid")
    #print(startgrid)
    
    #print(commandlist)
    return startgrid,commandlist

def add( a: tuple, b: tuple):
    return (a[0]+b[0], a[1]+b[1])


from functools import lru_cache
movedict = {"v":(1,0),"^":(-1,0),"<":(0,-1),">":(0,1)}

#@lru_cache
def makeonemove(robotpos,movesymbol, grid):
    
    move = np.array(movedict[movesymbol])    
    
    nextrobotpos  = (robotpos + move)
    tempgrid = copy.deepcopy(grid)
    tempgrid[*robotpos]= movesymbol
    tempgrid[*nextrobotpos]= "X"
    #print(tempgrid)

    movingtoplace = grid[*nextrobotpos]
    #print(f"{movingtoplace} at {nextrobotpos}")
    if grid[*nextrobotpos] =="#":
        n =0  #dont move.
        #print("blocked, stay")
        robotpos = robotpos
        pass # do nothing, stay in place.
    elif grid[*nextrobotpos] ==".":
        n =1 
        #print("move empty")
        robotpos = nextrobotpos
        
    elif grid[*nextrobotpos] == "O":
        n=1
        while grid[*(robotpos+n*move)] == "O":
            n +=1
            # n increments till it hits either wall, ball or empty space
            

        if grid[*(robotpos+move*n)] in "#":
            n=0 #dont change a thing, stay in 
            #print("boulder blocked, stay")
            pass
        else: # hit open space => move block & robot there
            nextballpos  = (robotpos[0]+n*move[0],robotpos[1]+n*move[1])
            grid[*nextballpos] = "O" 
            grid[*nextrobotpos] = "." # remove block, move it to  new pos.
            robotpos = nextrobotpos # and robto ca make a move.
            #print("moved self one, and ball(s)")
    #print(grid)
    return grid, robotpos
            
def calcGPSscore(inputgrid):
    boxpos_ = np.argwhere(inputgrid  =="O")
    print(boxpos_)
    return sum([b[0]*100+b[1] for b in  boxpos_])

 
        
    

def calc_a(startgrid,commandlist):
    robotpos = np.argwhere(startgrid =="@")[0]
    #startgrid[*(robotpos + movedict[commandlist[0]])]= "B"
    startgrid[*robotpos]= "."    
    pos_ =[]
    pos_.append(robotpos)
    grid = copy.deepcopy(startgrid)
    for movesymbol in commandlist:
        grid, robotpos= makeonemove(robotpos,movesymbol, grid)
        pos_.append(robotpos)
    #print("endgrid")
    #print(grid)
    return calcGPSscore(grid)

def calc_b():

    return 0 # answer b
################################################### end of solution ###################################################

## main script when file is run as script. 
if __name__ == "__main__":
    print(f"**** Day {day} *"+ "*"*14)
    # preprocessing
    data =  load_data(inputtype=inputtype) #"D","P"
    #print(data)
    startgrid,commandlist = parse(data)


    # timed exeution
    tic()
    answer_a= calc_a(startgrid,commandlist)

    t_a = toc()

    tic()
    answer_b = calc_b()
    t_b = toc()

    #printout
    #print("gpscalc")
    #print(calcGPSscore(np.array([ [l for l in "#######"], [l for l in "#...O.."],[l for l in "#......"]])))
    part = "a"

    print("*** Demo Input *"+ "*"*14 if inputtype == "D" else "*** Personal input *"+ "*"*14)
    print(f"* Answer {part}: {answer_a}")
    if submit == "a":
        submit(answer_a)

    part = "b"
    print(f"* Answer {part}: {answer_b}")
    if submit == "b":
        submit(answer_b)

    print("* CalcuationTime:   ")
    print(f"* Day {day} a: {t_a:2.3f}s")
    print(f"* Day {day} b: {t_b:2.3f}s")
    print("*"*30)


