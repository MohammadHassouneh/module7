#!/usr/bin/env python3
import sys

if len(sys.argv) > 1 :

    for i in range(1,len(sys.argv)):

        param=sys.argv[i]
        ism=sys.argv[i].find("ism")

        if ism == -1 :
            print(param+"ism")
else:

    print("none")

