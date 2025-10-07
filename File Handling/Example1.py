file = open("FirstPresidents.txt",'r')
# for line in file:
#     print(line, end='')
# file.close()

# listVar = [line.strip() for line in file]
# print(listVar)
# file.close()

def displaywithreadline(file):
    line = file.readline()
    while line != " ":
        print(line,end='')
        line = file.readline()
    file.close()

displaywithreadline(file)