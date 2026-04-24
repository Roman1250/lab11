import pandas as pd
import matplotlib.pyplot as plt

plt.style.use('ggplot')
plt.rcParams['figure.figsize'] = (15, 5)

# Завантаження даних за 2009 рік
# CSV-файл завантажте з: https://donnees.montreal.ca/dataset/velos-comptage
df = pd.read_csv('comptage_velo_2009.csv',
                 sep=';', encoding='latin1',
                 parse_dates=['Date'], dayfirst=True,
                 index_col='Date')

# --- Основні характеристики датафрейму ---
print("Перші рядки датафрейму:")
print(df.head())

print("\nІнформація про датафрейм:")
print(df.info())

print("\nОписова статистика:")
print(df.describe())

# --- Загальна кількість велосипедистів за рік ---
total = df.sum().sum()
print(f"\nЗагальна кількість велосипедистів за 2009 рік: {total:.0f}")

# --- Кількість по кожній велодоріжці ---
print("\nКількість велосипедистів по кожній велодоріжці:")
print(df.sum())

# --- Найпопулярніший місяць для трьох велодоріжок ---
cols = df.columns[:3].tolist()
df_monthly = df[cols].resample('ME').sum()
for col in cols:
    best = df_monthly[col].idxmax()
    print(f"Найпопулярніший місяць для '{col}': {best.strftime('%B %Y')}")

# --- Графік завантаженості першої велодоріжки по місяцях ---
first_col = df.columns[0]
df[first_col].resample('ME').sum().plot(
    kind='bar',
    title=f'Завантаженість велодоріжки "{first_col}" по місяцях (2009)',
    color='steelblue'
)
plt.xlabel('Місяць')
plt.ylabel('Кількість велосипедистів')
plt.tight_layout()
plt.savefig('velo_2009_chart.png', dpi=120)
plt.show()
