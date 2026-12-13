import numpy as np
import matplotlib.pyplot as plt 
import pandas as pd

plt.xkcd()
plt.rcParams['font.family'] = 'DejaVu Sans'  

data = pd.read_csv('data/data_hist.csv')

ages = data['Age']

median_age = np.median(ages.to_numpy())
print(median_age)
# bins = 5 # need 5 bins
bins = [10, 20, 30, 40, 50, 60, 70, 80, 90]

plt.hist(ages, bins=bins, edgecolor='black')

plt.axvline(median_age, color='red', label="Age Median")

plt.legend()

plt.title('Ages of Respondents')
plt.xlabel('Ages')
plt.ylabel('Total Respondents')

plt.tight_layout()

plt.savefig('save/histogram.png')
plt.show()