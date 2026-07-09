import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

messages = [
    ("Win a free iPhone now, click this link!!!", "spam"),
    ("Congratulations! You've won a $1000 cash prize, claim now", "spam"),
    ("URGENT: your account has been compromised, verify immediately", "spam"),
    ("Free entry into our weekly contest, text WIN to 80086", "spam"),
    ("Limited time offer, buy one get one free, click here", "spam"),
    ("You have been selected for a free cruise, call now", "spam"),
    ("Claim your free gift card before it expires today", "spam"),
    ("Cheap loans available, no credit check required, apply now", "spam"),
    ("Hot singles in your area want to meet you tonight", "spam"),
    ("Your package could not be delivered, click to reschedule", "spam"),
    ("Hey, are we still meeting for lunch tomorrow?", "ham"),
    ("Can you send me the report before end of day?", "ham"),
    ("Don't forget to pick up milk on your way home", "ham"),
    ("Happy birthday! Hope you have a wonderful day", "ham"),
    ("The meeting has been moved to 3pm, see you there", "ham"),
    ("Thanks for your help earlier, really appreciated it", "ham"),
    ("Let's catch up this weekend, it's been a while", "ham"),
    ("I left the keys on the kitchen counter for you", "ham"),
    ("Reminder: dentist appointment tomorrow at 10am", "ham"),
    ("Great game last night, did you see that final goal?", "ham"),
    ("Can you call me when you get a chance?", "ham"),
    ("Looking forward to seeing you at the wedding next month", "ham"),
    ("Free pizza for the team if we hit our deadline", "ham"),
    ("Act now, this exclusive deal won't last, buy today", "spam"),
    ("You are pre-approved for a $5000 credit limit, apply", "spam"),
    ("Mom says dinner is ready, come downstairs", "ham"),
    ("Final reminder: your subscription renews tomorrow", "ham"),
    ("Click here to unlock your free prize instantly", "spam"),
    ("What time does the movie start tonight?", "ham"),
    ("Congratulations, you qualify for a free vacation package", "spam"),
]

df = pd.DataFrame(messages, columns=["text", "label"])

print("Dataset Shape:", df.shape)
print(df.head())
print(df["label"].value_counts())

X = df["text"]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

vectorizer = CountVectorizer(stop_words="english", lowercase=True)

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

model = MultinomialNB()
model.fit(X_train_vec, y_train)

y_pred = model.predict(X_test_vec)

print("\nAccuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred, labels=["spam", "ham"])
cm_df = pd.DataFrame(cm, index=["spam", "ham"], columns=["spam", "ham"])

print("\nConfusion Matrix:")
print(cm_df)

new_messages = [
    "Claim your free reward now before it's too late",
    "Hey, want to grab coffee this afternoon?"
]

new_vec = vectorizer.transform(new_messages)
predictions = model.predict(new_vec)

for message, prediction in zip(new_messages, predictions):
    print(f"\nMessage: {message}")
    print(f"Prediction: {prediction}")

plt.figure(figsize=(6,5))
sns.heatmap(cm_df, annot=True, fmt="d", cmap="Purples")
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()