import nltk

nltk.data.path.append(r"C:\Users\santo\nltk_data")

# Part 1: Text splitting
text_1 = "India, officially the Republic of India,[j][20] is a country in South Asia. It is the world's seventh-largest country by area and its most populous.[21] Bounded by the Indian Ocean on the south, the Arabian Sea on the southwest, and the Bay of Bengal on the southeast, it shares land borders with Pakistan to the west,[k] China, Nepal, and Bhutan to the north, and Bangladesh and Myanmar to the east. In the Indian Ocean, India is near Sri Lanka and the Maldives.[l]"

print(text_1.split())

# Frequency distribution
fd = nltk.FreqDist(text_1.split())
print(fd)

# Part 2: Inaugural Corpus
from nltk.corpus import inaugural

print("Obama")

words = inaugural.words(fileids='2009-Obama.txt')[:100]
print(words)

f1 = nltk.FreqDist(words)
print(f1)