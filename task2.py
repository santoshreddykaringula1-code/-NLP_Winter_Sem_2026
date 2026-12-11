import nltk

nltk.data.path.append(r"C:\Users\santo\nltk_data")

from nltk.corpus import inaugural

print(inaugural.fileids())

print("Obama")
print(inaugural.words(fileids='2009-Obama.txt')[:50])

print("Trump")
print(inaugural.words(fileids='2017-Trump.txt')[:50])

print("Lincoln")
print(inaugural.words(fileids='1861-Lincoln.txt')[:50])