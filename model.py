import pandas as pd

spam_df = pd.read_csv("emails.csv", encoding='latin1')

spam_df.columns = ['text', 'label']

phish_df = pd.read_csv("phishing_email.csv", encoding='latin1')

phish_df.columns = ['text', 'label']

df = pd.concat([spam_df, phish_df], ignore_index=True)

df['label'] = pd.to_numeric(df['label'], errors='coerce')
df = df.dropna(subset=['label'])
df['label'] = df['label'].astype(int)
df['text'] = df['text'].str.replace(r"(?i)subject:", "", regex=True)

df['text'] = df['text'].str.lower()

from sklearn.utils import resample

df_majority = df[df.label == 0]
df_spam = df[df.label == 1]
df_phish = df[df.label == 2]

df_spam_upsampled = resample(df_spam,
                            replace=True,
                            n_samples=len(df_majority),
                            random_state=42)

df = pd.concat([df_majority, df_spam_upsampled, df_phish])

print(df.head())
print("\nLabel distribution:\n", df['label'].value_counts())

from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer(stop_words='english')

X = vectorizer.fit_transform(df['text'])
y = df['label']

print(X.shape)

from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

model = MultinomialNB()

model.fit(X_train, y_train)

from sklearn.metrics import accuracy_score

y_pred = model.predict(X_test)

print("Accuracy:", round((accuracy_score(y_test, y_pred)*100),2),"%")

import pickle

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("Model saved successfully!")