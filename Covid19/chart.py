import matplotlib.pyplot as plt

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

nigeria = [1450, 1600, 1700, 1650, 1800, 1750, 1600]

cameroon = [850, 870, 900, 920, 950, 940, 910]

kenya = [920, 1000, 1100, 1050, 1200, 1180, 1100]   

south_africa = [2300, 2450, 2500, 2480, 2600, 2550, 2400]

ghana = [790, 820, 850, 870, 900, 880, 860]

# BAR CHART: TOTAL CASES PER COUNTRY

countries = ['Nigeria', 'Cameroon', 'Kenya', 'South Africa', 'Ghana']
totals = [
    sum(nigeria),
    sum(cameroon),
    sum(kenya),
    sum(south_africa),
    sum(ghana)
]
plt.bar(countries, totals, color = 'purple')
plt.title("Total COVID-19 Cases (7 Days)")
plt.ylabel('Total cases')
plt.show()