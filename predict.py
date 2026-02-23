import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import joblib
import string

# Download required resources (run once)
# nltk.download('punkt')
# nltk.download('stopwords')
# nltk.download('wordnet')

punc = string.punctuation
english_stopwords = set(stopwords.words("english"))
wnet = WordNetLemmatizer()

def preprocess_text(sentences):
    cleaned_sentences = []

    for sentence in sentences:
        sentence = sentence.lower()

        # Tokenization
        tokens = word_tokenize(sentence)

        # Remove punctuation
        punctuation_filter = [word for word in tokens if word not in punc]

        # Remove stopwords
        filter_tokens = [word for word in punctuation_filter if word not in english_stopwords]

        # Lemmatization
        lemmatized_words = [wnet.lemmatize(word, "v") for word in filter_tokens]

        cleaned_sentences.append(" ".join(lemmatized_words))

    return cleaned_sentences


def predict_intent(user_input):

    vectorizer = joblib.load("tfidf.pkl")
    logistic = joblib.load("intent_clf_model.pkl")

    processed = preprocess_text([user_input])

    user_vector = vectorizer.transform(processed)

    prediction = logistic.predict(user_vector)

    return prediction[0]