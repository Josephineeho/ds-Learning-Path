import matplotlib.pyplot as plt

import matplotlib.pyplot as plt

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

nigeria = [1450, 1600, 1700, 1650, 1800, 1750, 1600]

cameroon = [850, 870, 900, 920, 950, 940, 910]

kenya = [920, 1000, 1100, 1050, 1200, 1180, 1100]

south_africa = [2300, 2450, 2500, 2480, 2600, 2550, 2400]

ghana = [790, 820, 850, 870, 900, 880, 860]

countries = ['Nigeria', 'Cameroon', 'Kenya', 'South Africa', 'Ghana']

total = [
    sum(nigeria),
    sum(cameroon),
    sum(kenya),
    sum(south_africa),
    sum(ghana)
]
# plt.bar( countries, total, color= "green")
plt.plot(days, cameroon, marker= 'o', linewidth= 2, color ="pink")
plt.plot(days, nigeria, color = "red", marker = "^")
plt.plot()
plt.title("Getting the maximum COVID19 cases")
plt.ylabel("total")
plt.grid(True)
plt.show()
