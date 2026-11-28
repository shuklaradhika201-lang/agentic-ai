# python inner working
# we have a interpretor where we give python code which we have to run the code is converted into byte code which is hidden but can be viewed at the time when we import files
# pvm is installed by our system when we download python and the pvm fetches the byte code this is our the program runs

# steps of code working
# 1. compile to byte code (here compiling the byte code is the intermediate step which doesnt mean that python is a compile language )
# 2.byte code is the low level code which is platform independent it only requires pvm to run it doesnt depend on the platform it is working on
# .pyc is compiled python and also called as frozen binaries 

# python ues algorithms to manage the changes in the source code like once we created a file and then we make some changes in the code then we dont redo the whole code we just do the changes in the source code which is commited now we dont chnage the entire source code we changes uodate the chnanges similarly as we do in git
# for creating pyc 2 things are imported source change and python version
# and there are different versions of python are available in the market we use cpython  
# pyc is created on imported file and basicaly all above steps are for imported file for optimization

# Python Virtual Machine
# this is machine in which continues loop is going on and whenever we feed a code to the pvm it is executed 
# python is called interpreter language because of pvm as pvm is interepreting the code line by line it not only works for byte code but we can directly feed the python code as well as to the machine
# pvm is also called a srun time engine
# byte code is not machine code 
# we majorly use cpython for standard implentation
# and some variant are jpythin, ironpython, stackless , pypy 