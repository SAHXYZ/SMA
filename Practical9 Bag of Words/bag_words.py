from sklearn.feature_extraction.text import CountVectorizer

documents = [
    "cloud computing is useful",
    "cloud computing is scalable",
    "data analytics is useful"
]

vectorizer = CountVectorizer()
matrix = vectorizer.fit_transform(documents)

print("Vocabulary:")
print(vectorizer.get_feature_names_out())

print("Bag of Words matrix:")
print(matrix.toarray())

pip install scikit-learn
