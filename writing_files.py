#coun_file = open("countries.txt","w")

#write = coun_file.write("This is the new text")
#print(write)


coun_file = open("countries.txt","a")

write = coun_file.write("\nThis is the new text")
print(write)


