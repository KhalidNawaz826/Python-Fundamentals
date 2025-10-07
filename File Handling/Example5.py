def main():
    file = open("FirstPresidents.txt",'a')
    list = ["\nJames Madison\n", "James Monroe\n"]
    file.writelines(list)
    file.write("John Q. Adams\n")
    file.close()
main()