
import nltk
nltk.data.path.append(r"C:\Users\santo\nltk_data")

from nltk.corpus import brown
print(brown.categories())
print(brown.words(categories='fiction')[:10])
print(brown.words(categories='adventure')[:10])
