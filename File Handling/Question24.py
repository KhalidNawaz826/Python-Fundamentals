with open("Cowboy.txt", "r") as infile, open("Cowboy3.txt", "w") as outfile:
    for line in infile:
        item, price = line.strip().split(',')
        price = float(price)

        if item.lower() == "saddle":
            price =   (20 / 100 ) * price

        
        outfile.write(f"{item},{price:.2f}\n")

print("Cowboy3.txt file created successfully with updated prices!")
