import matplotlib.pyplot as plt

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

nigeria = [1450, 1600, 1700, 1650, 1800, 1750, 1600]

cameroon = [850, 870, 900, 920, 950, 940, 910]

kenya = [920, 1000, 1100, 1050, 1200, 1180, 1100]

south_africa = [2300, 2450, 2500, 2480, 2600, 2550, 2400]

ghana = [790, 820, 850, 870, 900, 880, 860]


# CAMEROON LINE PLOT
plt.plot(days, cameroon, marker = 'o', color = 'green', linewidth = 2 )
plt.xlabel("Days")
plt.ylabel("Cases (In cameroon)")
plt.title("Anylising covid19 cases in Cameroon")
plt.grid(True)
plt.show()

