def main():
    infile = open("File1.txt",'r')
    set1 = {item + '\n' for item in infile}
    infile.close()
    infile = open("File2.txt",'r')
    set2 = {item + '\n' for item in infile}
    infile.close()

    outfile = open('Union.txt','w')
    outfile.writelines(set1.union(set2))
    outfile.close()
    outfile = open('Intersection.txt','w')
    outfile.writelines(set1.intersection(set2))
    outfile.close()
    outfile = open('Difference.txt','w')
    outfile.writelines(set1.difference(set2))
    outfile.close()
main()