state = input("Enter the name of a state:")

with open("StatesANC.txt",'r') as file:
    for line in file:
        line = line.rstrip().split(',')
        if state.lower() == line[0].lower():
            print("State: ",line[0])
            print("NickName: ",line[2])
            print("Capital: ",line[-1])
