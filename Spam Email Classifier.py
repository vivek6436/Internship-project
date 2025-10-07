# Spam Email Classifier using Naive Bayes & SVM
# Author: Vivek's AI Assistant

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer, TfidfTransformer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, accuracy_score

# ------------------------------------------------
# 1. Load Dataset (Example: SMS Spam Collection Dataset)
# ------------------------------------------------
# If you don't have the dataset, download from:
# https://archive.ics.uci.edu/ml/datasets/sms+spam+collection
data = pd.read_csv("spam.csv", encoding='latin-1')[['v1','v2']]
data.columns = ['label','message']

# Convert labels: ham = 0, spam = 1
data['label'] = data['label'].map({'ham':0, 'spam':1})

# ------------------------------------------------
# 2. Split Dataset
# ------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    data['message'], data['label'], test_size=0.2, random_state=42
)

# ------------------------------------------------
# 3. Naive Bayes Pipeline
# ------------------------------------------------
nb_model = Pipeline([
    ('vect', CountVectorizer()),             # Bag of Words
    ('tfidf', TfidfTransformer()),           # TF-IDF weighting
    ('clf', MultinomialNB()),                # Naive Bayes
])

nb_model.fit(X_train, y_train)
y_pred_nb = nb_model.predict(X_test)

print("---- Naive Bayes Results ----")
print("Accuracy:", accuracy_score(y_test, y_pred_nb))
print(classification_report(y_test, y_pred_nb))

# ------------------------------------------------
# 4. SVM Pipeline
# ------------------------------------------------
svm_model = Pipeline([
    ('vect', CountVectorizer()),
    ('tfidf', TfidfTransformer()),
    ('clf', LinearSVC()),                    # Support Vector Machine
])

svm_model.fit(X_train, y_train)
y_pred_svm = svm_model.predict(X_test)

print("---- SVM Results ----")
print("Accuracy:", accuracy_score(y_test, y_pred_svm))
print(classification_report(y_test, y_pred_svm))

# ------------------------------------------------
# 5. Test Custom Messages
# ------------------------------------------------
sample_emails = [
    "Congratulations! You've won a $1000 Walmart gift card. Click here to claim now.",
    "Hi John, can we reschedule the meeting to 3 PM tomorrow?",
]

print("\nSample Predictions (0 = Ham, 1 = Spam):")
print("Naive Bayes:", nb_model.predict(sample_emails))
print("SVM:", svm_model.predict(sample_emails))
