## dependencies

from helperfunctions import * ## all related imports done there.
from collections import Counter
import os
import sys
import logging

##### input 
inputtype  = "P" # D(emo) or P(ersonal)
runthese = ["a","b" ] #["a","b"]

submit = "none" #"a" , "b", "none"
demodata = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""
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
    day = 1 # change this!



##### helperfuntions for this day

################################################### begin of today's solution ###################################################
def load_data(inputtype="D"): #["D","P"]
    

    if inputtype =="D":
        data = demodata # personaldata
        #print("demo input ")
    else:
        personaldata = get_data(year= year,day = day)
        data = personaldata # 
        #print("personal input ")
    return data

def  parse(data=""):
    strlist = data.split("\n")
    intlist = [int(i) for i in strlist]
    return intlist

def calc_a(intlist):
    from collections import Counter
    
    
    return np.prod([int(key) for key, _ in sorted(Counter(intlist).items(), key=lambda item: item[1], reverse=True)[:3]])


def calc_b(intlist):

    return np.prod([int(key) for key, _ in sorted(Counter(intlist).items(), key=lambda item: item[1], reverse=False)[:3]]) # answer b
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
    


