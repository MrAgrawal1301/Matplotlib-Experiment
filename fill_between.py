import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data = pd.read_csv('data/data.csv')

ages = data['Age']
all_dev = data['All_Devs']
python = data['Python']
js = data['JavaScript']

overall_median = np.median(all_dev.to_numpy())

fig, (ax1, ax2) = plt.subplots(1, 2)

ax1.plot(ages, all_dev, linestyle='--', color='black', label="All Dev")
ax2.plot(ages, python, color = 'red', label= 'Python')

# part 1
ax1.fill_between(ages, python, overall_median, 
                where=(python>overall_median), interpolate=True, 
                alpha = 0.25, color='green', label='Above Median')

ax1.fill_between(ages, python, overall_median, 
                where=(python<=overall_median), interpolate=True, 
                alpha = 0.25, color='yellow', label='Below Median')


# part 2
ax2.fill_between(ages, python, all_dev, 
                where=(python>all_dev), interpolate=True, 
                alpha = 0.25, color='navy', label='Above Median')

ax2.fill_between(ages, python, all_dev, 
                where=(python<=all_dev), interpolate=True, 
                alpha = 0.25, color='gray', label='Below Median')

ax1.legend()
ax2.legend()

ax1.set_title('Python vs. Overall Median')
ax1.set_xlabel('Ages')

fig.suptitle('Median Salary (USD) by Age')

ax2.set_title('Python vs. All Developers')
ax2.set_xlabel('Ages')

plt.tight_layout()

plt.savefig('save/fill_betwenn.png')
plt.show()