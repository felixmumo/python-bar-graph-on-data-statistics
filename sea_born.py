#seaborn chart
import seaborn as sns
import matplotlib.pyplot as plt
# static data here
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# create a seaborn line plot
sns.lineplot(x=range(len(data)), y=data)
# set the title and labels
plt.title('Seaborn Line Plot')
plt.xlabel('Index')

plt.ylabel('Value')
# show the plot
plt.show()
