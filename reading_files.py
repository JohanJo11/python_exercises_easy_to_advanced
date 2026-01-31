coun_file = open("countries.txt","r")
for files in coun_file.readlines():
    print(files)
coun_file.close()