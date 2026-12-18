#!/usr/bin/env python3
import sys

""" 
if len(sys.argv) == 2 :
    result=sys.argv[1].count("z")
    if result > 0 :
        print(result * "z")
    else:   
     print("none") 

else:
    print("none")    

 """
if len(sys.argv) == 2 :
    string=sys.argv[1]
    z=""
    for i in string:
        if i == "z" :
            z+="z"    
    if z != "" :
        print(z)
    else:
        print("none")    
else:
    print("none")    
