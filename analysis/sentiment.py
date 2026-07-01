"""
Sentiment Analysis Module
"""

# from transformers import pipeline

# # Load once only
# sentiment_model = pipeline(
#     "sentiment-analysis"
# )


# Hugging Face Transformers Pipeline
# Even though we only import `pipeline` from the transformers library,
# it automatically downloads and loads a pretrained sentiment analysis model
# (typically DistilBERT or a similar model) from Hugging Face.
# The model is then used to classify text as POSITIVE or NEGATIVE.
# This provides deep-learning-based sentiment analysis without manually
# downloading, tokenizing, or loading the model ourselves.


# Using TextBlob instead of Hugging Face Transformers:
# - Faster startup and lower memory usage
# - No PyTorch or model download dependencies
# - Easier deployment to Streamlit Cloud and Docker
# - Sufficient for dashboard-level sentiment analytics
# - Can be upgraded later to FinBERT for finance-specific sentiment


from textblob import TextBlob

def analyze_sentiment(text):

    if not text:
        return "UNKNOWN"

    polarity = TextBlob(
        str(text)
    ).sentiment.polarity

    if polarity > 0:
        return "POSITIVE"

    elif polarity < 0:
        return "NEGATIVE"

    return "NEUTRAL"