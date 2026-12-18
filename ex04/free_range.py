#!/usr/bin/env python3
import sys

if len(sys.argv) == 3 and (int(sys.argv[1]) < int(sys.argv[2])):

    number1=int(sys.argv[1])
    number2=int(sys.argv[2])
    range=range(number1,number2+1)
    array=[]

    for i in range:

        array.append(i)

    print(array)

else:

    print("none")

