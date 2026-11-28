<<<<<<< HEAD

from helperfunctions import * ## all related imports done there.

year= 2024
day = 15 # change this!
inputtype  = "P" # D(emo) or P(ersonal)
submit = "none" #"a" , "b", "none"
##### helperfuntions for this day

################################################### begin of today's solution ###################################################
def load_data(inputtype="D"): #["D","P"]
    demodata = """##########
=======
## dependencies
from helperfunctions import * ## all related imports done there.
from collections import Counter
import sys
import logging
from logging.handlers import SysLogHandler

import logging
from itertools import chain


##### input 
inputtype  = "P" # D(emo) or P(ersonal)
runthese = ["b" ] #["a","b"]

submit = "none" #"a" , "b", "none"
demodata = """#######
#...#.#
#.....#
#..OO@#
#..O..#
#.....#
#######

<vv<<^^<<^^"""


i_data = """########
#..O.O.#
##@.O..#
#...O..#
#.#.O..#
#...O..#
#......#
########

<^^>>>vv<v>>v<<"""

l_data = """##########
>>>>>>> origin/main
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
<<<<<<< HEAD
v^^>>><<^^<>>^v^<v^vv<>v^<<>^<^v^v><^<<<><<^<v><v<>vv>>v><v^<vv<>v^<<^"""

    if inputtype =="D":
        data = demodata # personaldata
        #print("demo input ")
=======
v^^>>><<^^<>>^v^<v^vv<>v^<<>^<^v^v><^<<<><<^<v><v<>vv>>v><v^<vv<>v^<<^
"""
##### end input 

# get year and day
fname =  os.path.basename(__file__)
print(fname)
yd_ =fname.split("_")
year = 2000+ int(yd_[0][1:])
print(yd_[1])
try: #try to get from filename
    yd_ =fname.split("_")
    year = 2000+ int(yd_[0][1:])
    day = int(yd_[1][1:-3]) # drop .py
except:
    year = 2024
    day = 1 # change this!



##### helperfuntions for this day
from dataclasses import dataclass, field
from typing import Tuple

def sum_tuple(a,b):
    
    return (int(a[0]+b[0]),int(a[1]+b[1]))


def revert(tup,dir):
    return (tup[0]-dir[0],tup[1]-dir[1])

def invert(tup):
    return (-tup[0],-tup[1])

@dataclass
class aBox():
    active_corner: Tuple[int]
    filled_fields: list(Tuple[int])
    
    name: str # should be unique, ideally equal to item name
    
    def recalc_corner(self):
        self.filled_fields = [sum_tuple(self.active_corner,(0,0)), sum_tuple(self.active_corner,(1,0))] # rebuild box.

    def move_to(self,pos: Tuple[int]) -> None:
        self.active_corner = sum_tuple(pos,(0,0))
        self.recalc_corner()

    def cells_affected_if_moved(self,dir: Tuple[int]) -> list[Tuple[int]]:

        if dir[0]==0:#up down then two cells affected.
            affected_cells =[sum_tuple(self.filled_fields[0],dir),sum_tuple(self.filled_fields[1],dir)] #moving up or down.
            
        else:
            if dir[0]==-1: # left 
                affected_cells =[sum_tuple(self.filled_fields[0],dir)] #moving only left one affected
                
            else:
                affected_cells = [sum_tuple(self.filled_fields[1],dir)] #moving right, only right one affecte
        
        return affected_cells
        

    def move_dir(self,dir: Tuple) -> None:
        
        
        self.active_corner = sum_tuple(self.active_corner ,dir)
        self.recalc_corner()
        print(f"box {self.name} moved to {self.active_corner}")
        return True
    def cost(self):
        return (self.active_corner[1])*100 + (self.active_corner[0]+1)
    
    def __post_init__(self):
        self.recalc_corner()

@dataclass
class aMap():
    filled_fields: list(Tuple[int])
    box_pos_to_name: dict()
    walls: list(Tuple[int])
    robotpos: Tuple[int]
    boxes_present: list[aBox] 


################################################### begin of today's solution ###################################################
def load_data(inputtype=inputtype): #["D","P","I"]
    
    
    if inputtype =="D":
        data = demodata # personaldata
        #print("demo input ")
    elif inputtype =="I":
        data = i_data # personaldata
    elif inputtype =="L":
        data = l_data
>>>>>>> origin/main
    else:
        personaldata = get_data(year= year,day = day)
        data = personaldata # 
        #print("personal input ")
    return data

<<<<<<< HEAD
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
=======

def  parse(data=0):
    lines = data.split("\n")
    boxes = {}
    walls = []
    direction_list = []
    boxcount = 0
    for n,line in enumerate(lines):
        if len(line)==0:
            continue
        elif line[0] == "#": 
            # print("build map")
            for m,l in enumerate(line):

                pos  =(m*2,n)
                pos2  =(m*2+1,n)
                
                if l == "#":
                    walls.append(copy.deepcopy(pos))
                    walls.append(copy.deepcopy(pos2))
                
                elif l in "O0":
                    thisbox = aBox(active_corner=copy.deepcopy(pos),name=str(boxcount),filled_fields=[])
                    boxes[str(boxcount)]= thisbox
                    boxcount +=1
                elif l == ".":
                    pass
                elif l == "@":
                    
                    robotpos = copy.deepcopy(pos)
                    print("robotpos", pos)

        else:
            #map_dir_to_tuple = { "<": (0,-1),">": (0,1),"^":(-1,0),"v": (1,0)}
            map_dir_to_tuple = { "<": (-1,0),">": (1,0),"^":(0,-1),"v": (0,1)}
            direction_list.extend( [map_dir_to_tuple[dir_str] for dir_str in line])
                
                    
    #print(*lines,sep="\n")
    
    
    boxes_present = [str(b) for b in range(boxcount)]
    
    filled_fields = list(chain.from_iterable(map(lambda box: box.filled_fields , boxes.values())))
    filled_fields_boxnames = list(chain.from_iterable(map(lambda box: [box.name for _ in box.filled_fields] , boxes.values())))
    box_pos_to_name = dict(zip(filled_fields,filled_fields_boxnames))
    floorplan = aMap(filled_fields=filled_fields,box_pos_to_name=box_pos_to_name,walls=walls,robotpos=robotpos,boxes_present=boxes_present)
    #print(floorplan.__dict__, boxes_present,direction_list)
    return boxes,floorplan,direction_list


def check_move_possible(boxesmoving: list, floorplan:aMap, boxes: dict(), affected_squares:[Tuple[int]], dir: Tuple[int]) ->bool or dict(): 
    for nextpos in affected_squares:
        #print(f"checking {nextpos}")
        if nextpos in floorplan.walls: # hit a wall, stop the chain.
            print(f"bot or box hit a wall at {nextpos}")
            return False
        elif nextpos in floorplan.filled_fields: # if filled => ok
            
            box_name = floorplan.box_pos_to_name[nextpos]
            
            box = boxes[box_name]
            
            print(f"Encountered box {box_name} at {nextpos} in direction {dir}")        
            boxesmoving.append(box_name)
            print(f"This will affect to {boxes[box_name].cells_affected_if_moved(dir)}")            
            boxesmoving = check_move_possible(boxesmoving, floorplan, boxes, box.cells_affected_if_moved(dir), dir)
            
            if not(isinstance(boxesmoving,list)):
                if not(boxesmoving):                    
                    return False

    return boxesmoving

def calc_a(boxes,floorplan,direction_list): # did A before, in arturo

    return 0 # answer b

def calc_b(boxes: dict(),floorplan: aMap,direction_list: list) ->int:
    print(floorplan.__dict__)
    print(f"startpos {floorplan.robotpos}")
    print(direction_list)
    for dir in direction_list:
        
        
        wanttogoto = sum_tuple(floorplan.robotpos,dir)
        print(f"wantogo to {wanttogoto}")
        boxes_to_move = check_move_possible([], floorplan, boxes, [wanttogoto], dir)
        if boxes_to_move:
            if all(boxes_to_move):
                boxes_to_move = list(set(boxes_to_move))
            else:
                boxes_to_move = False


        if boxes_to_move: # if list not empty.
            for box_name in boxes_to_move:
                boxes[box_name].move_dir(dir=dir) # move the box in place & update internals . 
            ## then update floorplan.
            floorplan.filled_fields = list(chain.from_iterable(map(lambda box: box.filled_fields , boxes.values())))
            floorplan.filled_fields_boxnames = list(chain.from_iterable(map(lambda box: [box.name for _ in box.filled_fields] , boxes.values())))
            floorplan.box_pos_to_name = dict(zip(floorplan.filled_fields,floorplan.filled_fields_boxnames))
            floorplan.robotpos = copy.deepcopy(wanttogoto)
            print(f"Robot moved to {floorplan.robotpos}, after moving boxes {boxes_to_move}")
            print(f"- boxes {boxes_to_move} moved")
            
        elif isinstance(boxes_to_move,list) and len(boxes_to_move)==0:
            floorplan.robotpos = copy.deepcopy(wanttogoto)
            print(f"- Robot moved to empty square {floorplan.robotpos}")
            print(f"- No box moved")
            pass
        else:
            #floorplan.robotpos = revert(floorplan.robotpos,dir)
            pass
            
            print(f"- Robot position reset to {floorplan.robotpos}")
            print(f"boxes_coudnt_move")
        
        
    # every turn:
    # get walls & filled_fields list (up to date) => 
    #check affected_pos  line per line => check if box => next_affected . if wall => fail.

    # either all or nothing  anything
    # filled_fields = list(chain.from_iterable(map(lambda box: box.filled_fields , boxes.values())))                    

    print(boxes)
    #calc costs
    
    print("active corners")
    print([b.active_corner for b in boxes.values()])
    print([b.cost() for b in boxes.values()])
    answ = np.sum([b.cost() for b in boxes.values()])-len(boxes)
    return answ # answer a 

>>>>>>> origin/main
################################################### end of solution ###################################################

## main script when file is run as script. 
if __name__ == "__main__":
<<<<<<< HEAD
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

=======
    # Create a logger
    logger = logging.getLogger(os.path.basename(__file__[:-3]))
    # Create a console handler and set the level to debug
    console_handler_stdout = logging.StreamHandler()
    console_handler_stdout.setLevel(logging.DEBUG)
    filehandler = logging.FileHandler("debug.log")
    #filehandler.setLevel(logging.DEBUG)
    logging.basicConfig(level=logging.DEBUG, handlers = [console_handler_stdout,filehandler])


    logger.warning('Start')

    print(f"**** Day {day} *"+ "*"*14)
    # preprocessing
    data =  load_data(inputtype=inputtype) #"D","P"
    parsedinput = parse(data)
    
    if "a" in runthese:
        # timed exeution
        tic()
        answer_a= calc_a(*parsedinput)
        t_a = toc()
    else:
        answer_a = 0
        t_a = 0

    if "b" in runthese:
        tic()
        answer_b = calc_b()
        t_b = toc()
    else:
        answer_b = 0
        t_b = 0

    if inputtype == "D":
        coderuntype = "*** Demo Input *"+ "*"*14  
    elif inputtype == "P": 
        coderuntype = "*** Personal input *"+ "*"*14
    else: #other tests
        coderuntype = "*** TESTING input *"+ "*"*14


    #printout
    print(coderuntype)
    part = "a"
    print(f"* Answer {part}: {answer_a}")
    if submit == "a":
        submit(answer_a)
    # too high: 1486198
>>>>>>> origin/main
    part = "b"
    print(f"* Answer {part}: {answer_b}")
    if submit == "b":
        submit(answer_b)

    print("* CalcuationTime:   ")
    print(f"* Day {day} a: {t_a:2.3f}s")
    print(f"* Day {day} b: {t_b:2.3f}s")
    print("*"*30)
<<<<<<< HEAD
=======
    logger.info('Finished')
>>>>>>> origin/main


