with open("Oscars.txt",'r') as file:
    data = [gnre.rstrip().split(',') for gnre in file]
genreSet = {line[-1]for line in data}

counter = 0
for genre in sorted(genreSet):  
    if counter >= 4:
        print()
        counter = 0
    print(f"{genre:<20}", end=" ")
    counter += 1   

genre = input("\nEnter genre: ")
print("The Acedemy Award Winners are: ")
for line in data:
        if line[-1].lower() == genre.lower():  
            print(f"{line[0]:<20}")