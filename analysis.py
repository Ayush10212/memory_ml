from textblob import TextBlob
import random

def analyze_memory(text):
    blob = TextBlob(text)
    sentiment = blob.sentiment

    emotions = {
        "Joy": max(0, sentiment.polarity * 100),
        "Sadness": max(0, -sentiment.polarity * 100),
        "Calmness": max(0, (1 - abs(sentiment.polarity)) * 50),
        "Anger": max(0, -sentiment.polarity * 30),
        "Surprise": random.randint(0, 50)
    }

    thoughts = generate_inner_thoughts(sentiment.polarity)

    return emotions, thoughts

def generate_inner_thoughts(polarity):
    if polarity > 0.3:
        return "I felt like I was on top of the world, ready for anything."
    elif polarity < -0.3:
        return "Everything felt heavy, and I wasn't sure how to move forward."
    else:
        return "It was a moment of reflection, neither happy nor sad."
