import matplotlib.pyplot as plt

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

nigeria = [1450, 1600, 1700, 1650, 1800, 1750, 1600]

cameroon = [850, 870, 900, 920, 950, 940, 910]

kenya = [920, 1000, 1100, 1050, 1200, 1180, 1100]

south_africa = [2300, 2450, 2500, 2480, 2600, 2550, 2400]

ghana = [790, 820, 850, 870, 900, 880, 860]

# MULTI-LINE PLOT FOR CAMEROON, NIGERIA AND GHANA

plt.plot(days, cameroon, marker = 'o', color = 'green')
plt.plot(days, nigeria, marker = 's', color = 'blue')
plt.plot(days, ghana, marker = '^', color = 'orange')
plt.title("COVID-19 weekly Cases: Cameroon vs Nigeria vs Ghana")
plt.xlabel("Day")
plt.ylabel('Number of Cases')
plt.legend()
plt.grid(True)
plt.show()