def main():
    ## Create two files containing the first three presidents.
    outfile = open("FirstPresidents2.txt", 'w')
    createWithWritelines(outfile)
    outfile = open("FirstPresidents3.txt", 'w')
    createWithWrite(outfile)

def createWithWritelines(file):
    presdList = ["khalid","Abid","Mohsin"]
    # outfile = open("FirstPresidents2.txt", 'w')
    for i in range(len(presdList)):
        presdList[i] = presdList[i] + "\n"
    file.writelines(presdList)
    file.close()

def createWithWrite(file):
    presdlist = ["Khalid","abid","mohsin"]
    for i in range(len(presdlist)):
        presdlist[i] = presdlist[i] + '\n'
        file.write(presdlist[i])
    file.close()
main()