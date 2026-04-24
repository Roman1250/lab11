import pandas as pd

# Словник із ЛР №5: футбольна першість (9 команд, очки у порядку спадання)
teams = {
    "Shakhtar_Donetsk":   76,
    "Dynamo_Kyiv":        71,
    "Metalist_Kharkiv":   64,
    "Dnipro_Dnipro":      58,
    "Olimpik_Donetsk":    52,
    "Kolos_Kovalivka":    47,
    "Desna_Chernihiv":    41,
    "Mykolayiv":          35,
    "Kryvbas_Kryvyi_Rih": 28,
}

# Додаткові характеристики команд
wins           = [22, 20, 18, 16, 14, 12, 10,  8,  6]
draws          = [10, 11, 10, 10, 10, 11, 11, 11, 10]
losses         = [ 6,  7, 10, 12, 14, 15, 17, 19, 22]
goals_scored   = [68, 62, 55, 49, 44, 38, 32, 27, 20]
goals_conceded = [28, 33, 40, 45, 52, 56, 60, 67, 74]

# Створення датафрейму
df = pd.DataFrame({
    "Команда":         list(teams.keys()),
    "Очки":            list(teams.values()),
    "Перемоги":        wins,
    "Нічиї":           draws,
    "Поразки":         losses,
    "Голи_забито":     goals_scored,
    "Голи_пропущено":  goals_conceded,
})

print("=== Датафрейм ===")
print(df)

# --- Базовий аналіз ---
print("\nПерші 3 рядки (df.head(3)):")
print(df.head(3))

print("\nТипи даних (df.dtypes):")
print(df.dtypes)

print("\nРозміри датафрейму (df.shape):", df.shape)

print("\nОписова статистика (df.describe()):")
print(df.describe())

# --- Новий стовпець: різниця голів ---
df["Різниця_голів"] = df["Голи_забито"] - df["Голи_пропущено"]
print("\nДатафрейм із стовпцем 'Різниця_голів':")
print(df[["Команда", "Очки", "Різниця_голів"]])

# --- Фільтрація: команди з очками понад 50 ---
print("\nКоманди з очками > 50:")
print(df[df["Очки"] > 50][["Команда", "Очки"]])

# --- Сортування за спаданням різниці голів ---
print("\nСортування за 'Різниця_голів' (спадання):")
print(df.sort_values("Різниця_голів", ascending=False)[["Команда", "Різниця_голів"]])

# --- Групування та агрегація ---
print("\nСередні значення числових стовпців:")
print(df.select_dtypes(include="number").mean().round(2))

print("\nМаксимальне значення очок:", df["Очки"].max(),
      "->", df.loc[df["Очки"].idxmax(), "Команда"])
print("Мінімальне значення очок: ", df["Очки"].min(),
      "->", df.loc[df["Очки"].idxmin(), "Команда"])
print("Кількість унікальних значень очок:", df["Очки"].nunique())
