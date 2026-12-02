## dependencies

#from helperfunctions import * ## all related imports done there.
from collections import Counter
import os
import sys
import logging
#from helperfunctions import *
import numpy as np


##### input 
inputtype  = "P" # D(emo) or P(ersonal)
def tic():
    return 0
toc = tic

runthese="ab"
submit = "none" #"a" , "b", "none"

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
    year = 2026
    day = 2 # change this!



##### helperfuntions for this day

################################################### begin of today's solution ###################################################
def load_data(inputtype="D"): #["D","P"]
    

    if inputtype =="D":
        demodata ="obbvb" # 16
        d1 = """roygbv""" # 11
        d2 = """vbgyor""" # 30
        d3 = """vvvvvv""" # 35
        d4 = "roygbvroygbvroygbv"
        data = d4
    else:
        file = open(f"input{year}_0{day}.txt", "r")
        personaldata = file.read()
        file.close()
        #personaldata = get_data(year= year,day = day)
        data = personaldata 

    return data

def  parse(data=""):
    
    return data

def calc_a(poslist):
    vals = dict(zip("roygbv",range(6))) #["a","b"]
    dist = dict()
    for s in "roygbv":
        for e in "roygbv":
            if vals[e]>vals[s]:
                step =  vals[e]-vals[s]
            elif vals[e]==vals[s]:
                step = 6
            else:
                step =  abs(vals[s] -vals[e]-6)
            dist[s+e]=step
    print( dist) # lookup table
    startpos = 1
    poslist = "r"+poslist # start at red
    distlist = [] 
    for idx in range(len(poslist)-2):
        startpos = poslist[idx]
        endpos = poslist[idx+1]
        distlist.append(dist[startpos+endpos])
        print (f" {startpos+endpos}:{dist[startpos+endpos]}")    
    print (distlist)
    return sum(distlist)


def calc_b(poslist):
    # big shortcut fails if not all colors are present but i assume they are!
    # more efficient plan: order best steps => check if these are possible
    # only take these steps
    # if all colors occur, every step is worth 6 points, only 5p on changeover! => got to change 5 times
    # -6 for the first red
    return sum(Counter(poslist).values())*6-5-6 # answ b
################################################### end of solution ###################################################

## main script when file is run as script. 
if __name__ == "__main__":
    # Create a logger
    
    print(f"**** Day {day} *"+ "*"*14)
    # preprocessing
    data =  load_data(inputtype=inputtype) #"D","P"
    parsedinput = parse(data)
    
    if "a" in runthese:
        # timed exeution
        tic()
        answer_a= calc_a(parsedinput)
        print(answer_a)
        t_a = toc()
    else:
        answer_a = 0
        t_a = 0

    if "b" in runthese:
        tic()
        answer_b = calc_b(parsedinput)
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

    part = "b"
    print(f"* Answer {part}: {answer_b}")
    if submit == "b":
        submit(answer_b)

    print("* CalcuationTime:   ")
    print(f"* Day {day} a: {t_a:2.3f}s")
    print(f"* Day {day} b: {t_b:2.3f}s")
    print("*"*30)
    