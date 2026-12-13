import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv('data/data_scatter.csv')
counts = data['view_count']
likes = data['likes']
ratio = data['ratio']

plt.style.use('seaborn-v0_8-talk')

plt.scatter(counts, likes, c=ratio, cmap='summer', edgecolors='black', alpha=0.5, linewidths=1)

cbar = plt.colorbar()
cbar.set_label("Likes/Dislikes ratio")

plt.xscale('log')
plt.yscale('log')

plt.title('Trending YouTube Videos')
plt.xlabel('View Count')
plt.ylabel('Total Likes')

plt.tight_layout()

plt.savefig('save/scatterplot.png')
plt.show()