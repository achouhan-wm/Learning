import pandas as pd

data = {
    "Name": ["Aman", "Rahul"],
    "Age": [25, 30]
}

df = pd.DataFrame(data)
print(df)
print(df[df["Age"] > 25])

import matplotlib.pyplot as plt

x = [1,2,3]
y = [10,20,30]

plt.plot(x, y)
plt.show()