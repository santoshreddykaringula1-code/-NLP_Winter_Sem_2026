import nltk

nltk.data.path.append(r"C:\Users\santo\nltk_data")

from nltk.corpus import inaugural

print("Obama_2009")
text_1 = inaugural.words(fileids='2009-Obama.txt')[:100]
print(text_1)

print("\nObama_2013")
text_2 = inaugural.words(fileids='2013-Obama.txt')[:100]
print(text_2)

print("\nF1")
f1 = nltk.FreqDist(text_1)
print(f1.most_common(15))

print("\nF2")
f2 = nltk.FreqDist(text_2)
print(f2.most_common(15))