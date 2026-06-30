import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv('titanic.csv')
print(df.head())
print(df.describe())

df['Survived'].value_counts().plot(kind='bar')
plt.title('Survival Count')
plt.savefig('survival_count.png')
print('Analysis complete.')
