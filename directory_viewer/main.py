## python library for messing with with paths
import os, pathlib

## get absolute path ('/home/<user>')
# p = Path.home()

## state file name that'll be searched or created
# file_name = "example.txt"

## get final path
# file_path = p / file_name

## get/create file while setting alias
## using 'with' will always close file by itself
# with open(file_path, "w", encoding="utf-8") as file:
    
##     # write on the file
#     file.write("\ndeixe disso rapaz")
    
## PROJECT IDEA
## create a path viewer application

dirpath = pathlib.Path(__file__).resolve().parents[0]
spaces = "   "
dir_level = 0
offset = str(dirpath).count('/')

for root, dirs, files in os.walk(top=dirpath, topdown=True):    
    dir_level = root.count("/") - offset
    print(f"{spaces * dir_level}/{root.split('/')[-1]}")
    
    if files:
        dir_level += 1
        for file in files:
            print(f"{spaces * dir_level}{file}")    
            
# TODO refactor logic to work on other operational systems