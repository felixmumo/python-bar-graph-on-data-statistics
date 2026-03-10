import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Enhanced static data with more meaningful values
data = [25, 35, 20, 20]
labels = ['Category A', 'Category B', 'Category C', 'Category D']
colors = sns.color_palette("husl", len(data))  # Using seaborn color palette
explode = (0.05, 0, 0, 0)  # Slightly explode the first slice for emphasis

# Set the style and context
sns.set_style("whitegrid")
sns.set_context("talk")  # Larger fonts for better readability
plt.figure(figsize=(10, 8))

# Create enhanced pie chart
wedges, texts, autotexts = plt.pie(
    data, 
    labels=labels, 
    colors=colors,
    autopct='%1.1f%%',
    startangle=140,
    explode=explode,
    shadow=True,
    textprops={'fontsize': 12, 'fontweight': 'bold'},
    pctdistance=0.85,  # Distance of percentage labels from center
    labeldistance=1.1  # Distance of category labels from center
)

# Enhance percentage text
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(11)
    autotext.set_fontweight('bold')

# Add a circle at the center to create a donut chart effect (optional)
centre_circle = plt.Circle((0, 0), 0.70, fc='white', linewidth=2, edgecolor='gray')
fig = plt.gcf()
fig.gca().add_artist(centre_circle)

# Set the title with enhanced formatting
plt.title('Enhanced Seaborn Pie Chart\nDistribution of Categories', 
          fontsize=16, 
          fontweight='bold', 
          pad=20,
          color='navy')

# Add legend
plt.legend(wedges, labels,
          title="Categories",
          loc="center left",
          bbox_to_anchor=(1, 0, 0.5, 1),
          fontsize=11,
          title_fontsize=12)

# Add a subtle background color
plt.gca().set_facecolor('#f8f9fa')

# Adjust layout to prevent label cutoff
plt.tight_layout()

# Show the plot
plt.show()

# Optional: Print summary statistics
print("Pie Chart Summary:")
for label, value in zip(labels, data):
    percentage = (value / sum(data)) * 100
    print(f"{label}: {value} ({percentage:.1f}%)")
print(f"Total: {sum(data)}")
