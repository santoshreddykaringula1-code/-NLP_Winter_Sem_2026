import nltk
import random

nltk.data.path.append(r"C:\Users\santo\nltk_data")

from nltk.corpus import names

labeled_names = (
    [(name, 'male') for name in names.words('male.txt')] +
    [(name, 'female') for name in names.words('female.txt')]
)

def gender_features(name):
    return {'last_letter': name[-1].lower()}

random.shuffle(labeled_names)

featuresets = [
    (gender_features(n), gender)
    for (n, gender) in labeled_names
]

train_set = featuresets[5000:]
test_set = featuresets[:2000]

classifier = nltk.NaiveBayesClassifier.train(train_set)

print("Training completed")
print("Testing completed")
print("Model Accuracy:", nltk.classify.accuracy(classifier, test_set))