import matplotlib.pyplot as plt

names = ['Madhav', 'Rahul', 'John', 'David', 'Alex']
frequencies = [120, 90, 150, 110, 80]

plt.bar(names, frequencies)

plt.xlabel("Names")
plt.ylabel("Frequency")
plt.title("Frequency of Names")

plt.show()