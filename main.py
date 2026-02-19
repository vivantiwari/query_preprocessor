import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from textblob import TextBlob

stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    tokens = word_tokenize(text)
    filtered_tokens = [word for word in tokens if word not in stop_words]
    normalized_tokens = []
    for word in filtered_tokens:
        corrected_word = str(TextBlob(word).correct())
        normalized_tokens.append(corrected_word)
    return normalized_tokens

user_question = input("Enter your question: ")
processed_output = preprocess_text(user_question)
print("Processed Tokens:", processed_output)
