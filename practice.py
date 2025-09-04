import matplotlib.pyplot as plt
days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
study_Hours = [4, 3, 5, 3, 2, 8, 12]
plt.plot(days, study_Hours, marker = 'x', color ='red', linewidth  = 3)
plt.xlabel("Days")
plt.ylabel("study_Hours")

plt.grid(True)
plt.show()