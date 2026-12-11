import nltk

nltk.data.path.append(r"C:\Users\santo\nltk_data")

from nltk.corpus import inaugural

text_1 = inaugural.words(fileids='2009-Obama.txt')

f1 = nltk.FreqDist(text_1)

print(f1)