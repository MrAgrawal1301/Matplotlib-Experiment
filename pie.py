import matplotlib.pyplot as plt

plt.xkcd()

print(plt.style.available)

plt.style.use("fast")
plt.rcParams['font.family'] = 'DejaVu Sans'  # for xkcd

popularity = [59219, 55466, 47544, 36443, 35917, 31991]
language = ['JavaScript', 'HTML/CSS', 'SQL', 'Python', 'Java', 'C#']
explode = [0, 0, 0, 0.3, 0, 0]

plt.pie(popularity, labels=language, explode=explode,
        shadow=True, startangle=90, autopct= '%1.1f%%',
        wedgeprops={'edgecolor': "black"})

plt.title("My Awesome Pie Chart")

plt.tight_layout()

plt.savefig('save/pie.png')
plt.show()