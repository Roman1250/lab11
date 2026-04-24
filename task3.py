import nltk
from nltk.corpus import gutenberg, stopwords
from nltk.tokenize import word_tokenize
from collections import Counter
import matplotlib.pyplot as plt
import string

# Завантаження необхідних ресурсів NLTK
nltk.download('gutenberg')
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

# --- Завантаження тексту роману "Емма" Джейн Остін ---
raw    = gutenberg.raw('austen-emma.txt')
tokens = word_tokenize(raw)

# Кількість слів у тексті
print(f"Загальна кількість слів у тексті: {len(tokens)}")

# --- Топ-10 найбільш вживаних слів (без фільтрації) ---
freq_all  = Counter(tokens)
top10_all = freq_all.most_common(10)

print("\nТоп-10 найбільш вживаних слів (без фільтрації):")
for word, cnt in top10_all:
    print(f"  {word!r}: {cnt}")

words_all, counts_all = zip(*top10_all)
plt.figure(figsize=(10, 5))
plt.bar(words_all, counts_all, color='royalblue')
plt.title('Топ-10 слів у тексті austen-emma.txt (без фільтрації)')
plt.xlabel('Слово')
plt.ylabel('Частота')
plt.tight_layout()
plt.savefig('top10_raw.png', dpi=120)
plt.show()

# --- Видалення стоп-слів та пунктуації ---
stop_words = set(stopwords.words('english'))
punct      = set(string.punctuation)
filtered   = [
    w.lower() for w in tokens
    if w.lower() not in stop_words and w not in punct and w.isalpha()
]

print(f"\nКількість слів після фільтрації: {len(filtered)}")

freq_filtered  = Counter(filtered)
top10_filtered = freq_filtered.most_common(10)

print("\nТоп-10 слів після видалення стоп-слів та пунктуації:")
for word, cnt in top10_filtered:
    print(f"  {word!r}: {cnt}")

words_f, counts_f = zip(*top10_filtered)
plt.figure(figsize=(10, 5))
plt.bar(words_f, counts_f, color='darkorange')
plt.title('Топ-10 слів після фільтрації (austen-emma.txt)')
plt.xlabel('Слово')
plt.ylabel('Частота')
plt.tight_layout()
plt.savefig('top10_filtered.png', dpi=120)
plt.show()
