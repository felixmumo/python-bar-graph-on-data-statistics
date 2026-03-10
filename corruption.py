#sample coruption statistics code for 10  years against money amounts from reports
import matplotlib.pyplot as plt 
years = [2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019]
corruption_amounts = [500000, 750000, 600000, 800000, 900000, 850000, 950000, 1000000, 1100000, 1200000]    
#bar graph
plt.bar(years, corruption_amounts, color='red')
plt.xlabel('Year')
plt.ylabel('Corruption Amount (in USD)')
plt.title('Corruption Amounts Over 10 Years')
plt.xticks(years)
plt.grid(axis='y')
plt.show()
