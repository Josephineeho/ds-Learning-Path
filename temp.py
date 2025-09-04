import matplotlib.pyplot as plt

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'] #days of the week
temperatures = [24, 26, 23, 25, 27, 28, 26] #temps recorded in deg C

plt.plot(days, temperatures, marker = 'o', color = 'skyblue', linewidth = 2) #create line plot

# add labels and titles
plt.title("Weekly Temperature report")
plt.xlabel('Days')
plt.ylabel('Temperature (deg C)')

# show grid and plot
plt.grid(True)
plt.show()