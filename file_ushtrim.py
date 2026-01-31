import re

def read_files(filename):
    """
    Lexon filename dhe kthen content brenda txt file 
    """
    try:
        with open(filename,"r") as f:
            return f.read()
    except FileNotFoundError:
        print("File not found...Check your filename")

def sum_of_numbers(num):
    """
    Gjejme shumen e numrave brenda 1.txt 
    """
    try:
        digits = re.findall(r'\d+', num)                  
        print(digits)
        total_sum = sum(int(x) for x in digits)           #metode e gatshme per te mbledhur numrat me nj-tj brenda nje array
        return f"Total sum of numbers: {total_sum}"
    except TypeError:
        print("File not found...Check your path")

def list_words(words):
    """ 
    Gjejme fjalet dhe sa here shfaqen te 2.txt   
    """
    fruits = re.findall(r'\w+',words)
    #print(fruits)
    count = []
    for fruit in fruits:
        counter = 0
        for i in fruits:
            if fruit == i:
                counter+=1
        count.append(counter)
    return f"Words: {fruits}\nCounts: {count}"

def find_most_common(wrd):
    """
    Gjej fjalen qe gjendet me shpesh ne 3.txt 
    """
    most_common = re.findall(r'\w+',wrd)
    max_count = 0
    most_frequent_word = []

    for word in most_common:
        count = 0
        for i in most_common:
            if word == i:
                count+=1
        if count>max_count:
            max_count = count
            most_frequent_word = [word]
        elif count == max_count:
            most_frequent_word.append(word)

    if len(most_frequent_word) == 1:
        return f"Most frequent word: {most_frequent_word} (appeared {max_count} times)"
    else:
        return most_frequent_word


def main():
    filename = input("Enter the filename: ")
    content = read_files(filename)

    if filename[0].startswith('1'):
        total = sum_of_numbers(content)
        print(total)
    elif filename[0].startswith('2'):
        fruits = list_words(content)
        print(fruits)
    elif filename[0].startswith('3'):
        most_frequent = find_most_common(content)
        print(most_frequent)

if __name__ == "__main__":
    main()

