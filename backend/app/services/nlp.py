import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import string

# Download required NLTK data (runs once)
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('punkt_tab')

# Initialize NLP tools
lemmatizer = WordNetLemmatizer()
analyzer = SentimentIntensityAnalyzer()
stop_words = set(stopwords.words('english'))

def preprocess_text(text: str) -> str:
    """Handles Tokenization, Stop-word filtering, and Lemmatization"""
    if not text or not text.strip():
        return ""
        
    # 1. Clean Text (lowercase and remove punctuation)
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # 2. Tokenization
    tokens = word_tokenize(text)
    
    # 3. Stop-word Filtering & 4. Lemmatization
    processed_tokens = [
        lemmatizer.lemmatize(word) 
        for word in tokens 
        if word not in stop_words
    ]
    
    # Return Processed Text
    return " ".join(processed_tokens)

def analyze_sentiment(text: str) -> dict:
    """Calculates VADER sentiment and assigns Positive/Negative/Neutral tags"""
    if not text or not text.strip():
        return {"error": "Invalid or empty input"}

    processed_text = preprocess_text(text)
    
    # Calculate Compound Score using VADER
    scores = analyzer.polarity_scores(processed_text)
    compound_score = scores['compound']
    
    # Determine Sentiment Category
    if compound_score >= 0.05:
        sentiment = "Positive"
    elif compound_score <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
        
    return {
        "original_text": text,
        "processed_text": processed_text,
        "compound_score": compound_score,
        "sentiment": sentiment
    }