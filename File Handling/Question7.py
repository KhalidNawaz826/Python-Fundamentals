#7.DOW
#Write a program that displays the symbols for the 30 DOW stocks in alpha
#betical order. When the user enters one of the symbols, the information shown in 
#Fig. 5.13 should be displayed. The Price/Earnings ratio should be calculated as the 
#price of a share of stock on 12/31/2013 divided by the 2013 earnings per share.

def main():
    companyList = displaySymbol()
    choice = input("Enter Symbol: ").upper()
    companyInfo(companyList,choice)

def displaySymbol():   
    file = open("DOW.txt",'r')
    compnayList = [line.rstrip() for line in file]
    file.close()
    companySymbolList = []
    for company in compnayList:
        data = company.split(',')
        companySymbolList.append(data[1])
    counter = 0
    for symbol in companySymbolList:
        print(symbol,end="  ")
        counter +=1
        if counter==10:
            print()
            counter=0
    return compnayList

def companyInfo(list,choice):
    for company in list:
        data = company.split(',')
        if data[1]==choice:
            print("company: ",data[0])
            print("Industry: ",data[3])
            print("Exchange: ",data[2])
            print("Growth in 2013: ",data[-2])
            print("Price/Earning Ration in 2013: ",data[-1])

main()