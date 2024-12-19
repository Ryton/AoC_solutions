
from helperfunctions import * ## all related imports done there.
from functools import lru_cache
year= 2024
day = 19 # change this!
inputtype  = "P" # D(emo) or P(ersonal)
submit = "none" #"a" , "b", "none"
##### helperfuntions for this day

################################################### begin of today's solution ###################################################
def load_data(inputtype="D"): #["D","P"]
    demodata = """r, wr, b, g, bwu, rb, gb, br

brwrr
bggr
gbbr
rrbgbr
ubwu
bwurrg
brgr
bbrgwb"""

    if inputtype =="D":
        data = demodata # personaldata
        #print("demo input ")
    else:
        personaldata = get_data(year= year,day = day)
        data = personaldata # 
        #print("personal input ")
    return data

def  parse(data=0):
    towels=[]
    flags =[]
    for n,line in enumerate(data.splitlines()):
        if n ==0:
            towels =  line.split(", ")
        elif n>1:
            flags.append(line)
    #print("towels")
    #print(*towels, sep=";")
    #print("flags", )
    #print(*flags, sep=";")


    return towels, flags


def check_possiblewith_recursion(towels,currflag = "bggr"):

    if len(currflag) == 0:
        return True
    else:
        for towel in towels:
            #print(towel)
            #print(f"eval {currflag[:len(towel)]} vs {towel}" )
            answer = []
            if (towel == currflag[:len(towel)]):
                curranswer = check_possiblewith_recursion(towels,currflag = currflag[len(towel):])
                if curranswer:
                    return True                    
                answer.append(curranswer)

    return any(answer)
            
@lru_cache
def check_amountwith_recursion(currflag = "bggr"):
    curranswer=0
    if len(currflag) == 0:
        return 1
    else:
        for towel in towels:
            #print(towel)
            #print(f"eval {currflag[:len(towel)]} vs {towel} (depth {recursiondepth})" )
            if (towel == currflag[:len(towel)]):
                curranswer += check_amountwith_recursion(currflag = currflag[len(towel):])
    return curranswer
            
    
    

def calc_a(towels, flags):
    nfound =0 
    for flag  in flags:
        #print(flag)
        if check_possiblewith_recursion(towels,currflag = flag):
            nfound  +=1
            #print( f"flag {flag}: possible")
        
            
            #print( f"flag {flag}: NOT possible")
    return nfound # answer a 

def calc_b(towels, flags):
    summed =0 
    for flag  in flags:
        #print(flag)

        curransw = check_amountwith_recursion(currflag = flag)
        #print(f"{flag} can be made in {curransw} ways")
        summed  += curransw
    return summed # answer b
################################################### end of solution ###################################################

## main script when file is run as script. 
if __name__ == "__main__":
    print(f"**** Day {day} *"+ "*"*14)
    # preprocessing
    data =  load_data(inputtype=inputtype) #"D","P"
    towels, flags = parse(data)
    
    # timed exeution
    tic()
    answer_a= calc_a(towels, flags)
    t_a = toc()

    tic()
    answer_b = calc_b(towels, flags)
    t_b = toc()

    #printout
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


