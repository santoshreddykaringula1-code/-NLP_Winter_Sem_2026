import nltk

nltk.data.path.append(r"C:\Users\santo\nltk_data")

from nltk.corpus import inaugural
from nltk.corpus import stopwords
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# Get Obama's 2009 speech
text = inaugural.raw(fileids='2009-Obama.txt')

# Remove common English words
stop_words = set(stopwords.words('english'))

# Generate Word Cloud
wordcloud = WordCloud(
    width=1000,
    height=600,
    background_color='white',
    stopwords=stop_words,
    min_font_size=10
).generate(text)

# Display Word Cloud
plt.figure(figsize=(12, 6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.show()