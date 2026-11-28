#!/usr/bin/env python3
from helperfunctions import * ## all related imports done there.

year= 2024
day = 16 # change this!
inputtype  = "P" # D(emo) or P(ersonal)
submit = "none" #"a" , "b", "none"


MAXVAL = np.inf
INIT_FIELD_VALS = 9E5 # 99#
turncost =    1000 # 1  
stepcost = 1 #0.1 # 

START_FIELD_VAL = 0


##### helperfuntions for this day

################################################### begin of today's solution ###################################################
def load_data(inputtype="P"): #["D","P"]
    

    if inputtype =="D":
        demodata = """###############
#.......#....E#
#.#.###.#.###.#
#.....#.#...#.#
#.###.#####.#.#
#.#.#.......#.#
#.#.#####.###.#
#...........#.#
###.#.#####.#.#
#...#.....#.#.#
#.#.#.###.#.#.#
#.....#...#.#.#
#.###.#.#.#.#.#
#S..#.....#...#
###############"""
        data = demodata.lstrip() # personaldata
        ##print("demo input ")
    elif inputtype== "M":
        data = """#################
#...#...#...#..E#
#.#.#.#.#.#.#.#.#
#.#.#.#...#...#.#
#.#.#.#.###.#.#.#
#...#.#.#.....#.#
#.#.#.#.#.#####.#
#.#...#.#.#.....#
#.#.#####.#.###.#
#.#.#.......#...#
#.#.###.#####.###
#.#.#...#.....#.#
#.#.#.#####.###.#
#.#.#.........#.#
#.#.#.#########.#
#S#.............#
#################"""
    
    elif inputtype=="R":
        rowdata = """######
#S..E#
######"""
        data =rowdata

    elif inputtype=="O":
        owndata = """######
#....#
#.#..#
#.#E.#
#S.#.#
######"""
        data = owndata
    elif inputtype=="M":
        mindata = """####
##.#
#S.#
####"""
        data = mindata
    else:

        personaldata = get_data(year= year,day = day)
        data = personaldata # 
        ##print("personal input ")
    return data


def  parse(data=0):
    #print(data)
    lines = data.split("\n")
    #print(lines)
    nrows,ncols = len(lines),len(lines[0])
    themap =  np.zeros((4,nrows,ncols))

    endpos = [0,0] # if not defined.
    for r,line in enumerate(lines):
        for c,l in enumerate(line):
            themap[:,r,c] = MAXVAL if l =="#" else INIT_FIELD_VALS
            if l =="S":
                startpos =(r,c)
            elif l=="E":
                endpos =(r,c)
    ##print(startpos, endpos,themap)

    themap[0,startpos[0],startpos[1]]= START_FIELD_VAL
    themap[0,startpos[0],startpos[1]-1]= START_FIELD_VAL-1

    #print(f"{startpos=}")    
    #print("startmap", themap)

    return startpos, endpos,themap

#from functools  import lru_cache

#@lru_cache
def flood_left_or_right(themap, curr_direction_index= 0):
    
    
    direction_map =  [(0,1),(-1,0),(0,-1),(1,0)]  ## left, up,right, down
    #direction_map  =  [(0,1),(-1,0),(0,-1),(1,0)]  #inverse_
    
    _, nrows,ncols = themap.shape
    #print(f"nrows, ncols {nrows},{ncols}")
    
    to_idx1, from_idx1,from_idx2 =  (curr_direction_index + np.array([0,1,3]))  %4
    to_idx = to_idx1
    
    #print(to_idx1, from_idx1,from_idx2)
    #print(to_idx1, from_idx1,from_idx2 )
    
    from_dir1 = direction_map[from_idx1]
    from_dir2 = direction_map[from_idx2]
    to_dir1  = direction_map[to_idx1]
    #print(to_dir1)
    r_iter_1 =range(nrows)[1:-1]
    r_iter_2  =range(nrows)[1:-1][::-1]
    c_iter1 = range(ncols)[1:-1]
    c_iter2 = range(ncols)[1:-1][::-1]

    if to_dir1[0] ==0: # then its a colum dir => row order doesnt matter.
        if to_dir1[1]>0:
            row_iterator = r_iter_1
            col_iterator  = c_iter1
        else:
            row_iterator = r_iter_1
            col_iterator  = c_iter2

        for r in row_iterator:
            for c in col_iterator:
                if themap[to_idx,r,c]< np.inf:
                            #print(f"min of:")
                            #print(f"-  {themap[to_idx,r,c]=}")
                            #print(f"-  {themap[to_idx,r-to_dir1[0],c-to_dir1[1]]+stepcost=}, index {to_idx},{r-to_dir1[1]},{c-to_dir1[0]}")
                            #print(f"-  {themap[from_idx1,r-from_dir1[0],c-from_dir1[1]]+turncost+stepcost=}")
                            #print(f"-  {themap[from_idx2,r-from_dir2[0],c-from_dir2[1]]+turncost+stepcost=}")
                                
                            themap[to_idx,r,c] = np.min([
                                                        themap[to_idx,      r,              c],
                                                        themap[to_idx,      r-to_dir1[0],   c-to_dir1[1]]       +stepcost, 
                                                        themap[from_idx1,   r-to_dir1[0],   c-to_dir1[1]]     +turncost+stepcost, 
                                                        themap[from_idx2,   r-to_dir1[0],   c-to_dir1[1]]     +turncost+stepcost
                                                        ])
                            #print(f"Result : {themap[to_idx,r,c]}")

    else:
        if to_dir1[1]>0:
            col_iterator  = c_iter1
            row_iterator = r_iter_1
        else:
            col_iterator  = c_iter1
            row_iterator = r_iter_2
        for c in col_iterator: #column first, then row.
            for r in row_iterator:
                if themap[to_idx,r,c]< np.inf:
                            #print(f"min of:")
                            #print(f"-  {themap[to_idx,r,c]=}")
                            #print(f"-  {themap[to_idx,r-to_dir1[0],c-to_dir1[1]]+stepcost=}, index {to_idx},{r-to_dir1[1]},{c-to_dir1[0]}")
                            #print(f"-  {themap[from_idx1,r-from_dir1[0],c-from_dir1[1]]+turncost+stepcost=}")
                            #print(f"-  {themap[from_idx2,r-from_dir2[0],c-from_dir2[1]]+turncost+stepcost=}")
                                
                            themap[to_idx,r,c] = np.min([
                                                        themap[to_idx,      r,              c],
                                                        themap[to_idx,      r-to_dir1[0],   c-to_dir1[1]]       +stepcost, 
                                                        themap[from_idx1,   r-to_dir1[0],   c-to_dir1[1]]     +turncost+stepcost, 
                                                        themap[from_idx2,   r-to_dir1[0],   c-to_dir1[1]]     +turncost+stepcost
                                                        ])
                            #print(f"Result : {themap[to_idx,r,c]}")

    return themap

def calc_a(startpos, endpos,themap):

    endtile = endpos
    


    for i in range(1500):
        
             
        print(i)
        themap = flood_left_or_right( themap ,i)
        #print(f"map at step {i}:")
        #print(themap)
        
            
        answer_a =  np.min(themap[:,endtile[0],endtile[1]])
        print(answer_a)
        
    #import numpy as np
    #print(np.min(themap,axis=0))
    return answer_a # answer a 

def calc_b(*args):

    return 0 # answer b
################################################### end of solution ###################################################

## main script when file is run as script. 
if __name__ == "__main__":
    #print(f"**** Day {day} *"+ "*"*14)
    # preprocessing
    data =  load_data(inputtype=inputtype) #"D","P"
    parsedinput = parse(data)
    
    # timed exeution
    tic()
    answer_a= calc_a(*parsedinput)
    t_a = toc()

    tic()
    answer_b = calc_b(*parsedinput)
    t_b = toc()

    #printout
    part = "a"

    #print("*** Demo Input *"+ "*"*14 if inputtype == "D" else "*** Personal input *"+ "*"*14)
    #print(f"* Answer {part}: {answer_a}")
    if submit == "a":
        submit(answer_a)

    part = "b"
    #print(f"* Answer {part}: {answer_b}")
    if submit == "b":
        submit(answer_b)

    #print("* CalcuationTime:   ")
    #print(f"* Day {day} a: {t_a:2.3f}s")
    #print(f"* Day {day} b: {t_b:2.3f}s")
    #print("*"*30)


