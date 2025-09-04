import matplotlib.pyplot as plt

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

nigeria = [1450, 1600, 1700, 1650, 1800, 1750, 1600]

cameroon = [850, 870, 900, 920, 950, 940, 910]

kenya = [920, 1000, 1100, 1050, 1200, 1180, 1100]

south_africa = [2300, 2450, 2500, 2480, 2600, 2550, 2400]

ghana = [790, 820, 850, 870, 900, 880, 860]

# WHICH COUNTRY HAD THE HIGHEST AVERAGE DAILY CASES

averages = {
    'Nigeria': sum(nigeria)/7,
    'Cameroon': sum(cameroon)/7,
    'Kenya': sum(kenya)/7,
    'South Africa': sum(south_africa)/7,
    'Ghana': sum(ghana)/7
}

# fine max average
highest_avg_country = max(averages, key = averages.get)
print(f"Highest average daily cases: {highest_avg_country} with {averages[highest_avg_country]: .2f} cases/day")