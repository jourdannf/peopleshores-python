from pathlib import Path

def copy(file_path):
    #read file
    #write it's information into a new file
    #rename file to be copy-(i)

    with open(file_path, "r") as f:
        for line in f:
            new_path_name = Path(file_path).stem + "_copy.txt"
            idx = 0

            while (Path(new_path_name).is_file()):
                idx += 1
                new_path_name = Path(new_path_name).stem + "_" + str(idx) + ".txt"
            
            with open(new_path_name , "w") as c:
                c.write(line)

def cat(f1, f2, f3, new_file_path):
    with open(new_file_path, "w") as f:
        with open(f1, "r") as f1:
            for line in f1:
                f.write(line)
        with open(f2, "r") as f2:
            for line in f2:
                f.write(line)
        with open(f3, "r") as f3:
            for line in f3:
                f.write(line)

def count(file_path):
    line_num = 0
    
    with open(file_path, "r") as f:
        for line in f:
            line_num += 1
    print(line_num)

command = input(" ")

with open("./history.txt")
    while command != "end":
        #call command
