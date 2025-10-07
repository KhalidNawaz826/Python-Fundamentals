def main():
    listNames = createListPresident("USPres.txt")
    print(listNames)
    createNewFile(listNames,"Both.txt","VPres.txt")

def createListPresident(file):
    file = open(file,'r')
    Names = [name.strip() for name in file]
    file.close
    return Names

def createNewFile(listNames,bothfile,file):
    newfile = open(bothfile,'w')
    oldfile = open(file,'r')

    for name in oldfile:
        if name.strip() in listNames:
            newfile.write(name)
    newfile.close()
    oldfile.close()

main()