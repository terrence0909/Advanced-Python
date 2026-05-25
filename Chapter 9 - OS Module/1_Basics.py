import os

# print(os.getcwd()) # get te current working directory
# print(os.path.abspath(__file__)) # get the absolute path of the current file
# print(os.path.dirname(os.path.abspath(__file__))) #get the directory name of the  
# print(os.listdir()) # list all files and directories in the current directory

for i in os.listdir():
    if os.path.isfile(i):
        print(f"{i} is a file")
    elif os.path.isdir(i):
        print(f"{i} is a directory")