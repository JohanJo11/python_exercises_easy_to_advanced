#kodi pa funksione dhe pa try/except

import re

filename = input("Enter your filename: ")
try:
    with open(filename,"r") as f:
        content = f.read()
        #print(content)
except FileNotFoundError:
    print("File not found...Check your filename")

#Shuma e numrave
if filename[0].startswith('1'):
    #print(filename)
    digits = re.findall(r'\d+', content)
    #print(digits)
    total_sum = 0
    for d in digits:
        total_sum+= int(d)
        print(total_sum)

#Frutat
elif filename[0].startswith('2'):
    #print(filename)
    fruits = re.findall(r'\w+',content)
    #print(fruits)
    count = []
    for fruit in fruits:
        counter = 0
        for i in fruits:
            if fruit == i:
                counter+=1
        count.append(counter)
    print(fruits,count)

elif filename[0].startswith('3'):
    most_common = re.findall(r'\w+',content)
    print(most_common)
    max_count = 0
    most_frequent_word = 0

    for word in most_common:                    #iterojme cdo fjale brenda listes
        count = 0                               #per cdo fjale count eshte 0(count tregon sa here shfaqet fjala)
        for i in most_common:                   #iterojme prape
            if word == i:                       #sa here qe gjejme fjale te njejta ndermjet 2 loops
                count+=1                        #rrisim count
        if count>max_count:
            max_count = count
            most_frequent_word = word
    print(most_frequent_word,max_count)
