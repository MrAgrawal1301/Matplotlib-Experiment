import matplotlib.pyplot as plt  
from matplotlib import dates as mlt_dates
import pandas as pd

data = pd.read_csv('data/data_date.csv')

data['Date'] = pd.to_datetime(data['Date'])
data.sort_values('Date', inplace=True)

dates = data['Date']
close = data['Close']

plt.plot_date(dates, close, linestyle = 'solid')

plt.gcf().autofmt_xdate()

plt.title('Bitcoin Price')
plt.xlabel("Dates")
plt.ylabel("Closing Price")

plt.tight_layout()
plt.show()