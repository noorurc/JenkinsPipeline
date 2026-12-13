
with open("myfile.txt") as f:
    file_data = f.readlines()
    for line in file_data:
        print(line)