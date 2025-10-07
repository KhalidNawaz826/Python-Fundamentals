def main():
    statelist = createstatelist("states.txt")
    # print("Main Function: ",statelist)
    createsortedtextfile(statelist, "sortedstate.txt")

def createstatelist(file):
    file = open(file,'r')
    statelist = [cn.strip() for cn in file]
    file.close()
    # print(statelist)
    return statelist

def createsortedtextfile(listName,fileName):
    # print(listName)
    listName.sort()
    # print(listName)
    file = open(fileName,'w')
    for i in range(len(listName)):
        listName[i] = listName[i] + '\n'
        file.write(listName[i])
    file.close
main()
    