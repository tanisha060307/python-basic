import matplotlib.pyplot as plt
def profit():
    months=[]
    profits=[]
    for i in range(12):
        profit=float(input(f"Enter profit for month {i+1}: "))
        months.append(i+1)
        profits.append(profit)
    plt.plot(months,profits,marker='o')
    plt.title("Company Profits Over 12 Months")
    plt.xlabel("Months")    
    plt.ylabel("Profits")
    plt.grid()
    plt.show()
profit()