import re
from collections import Counter

class TextAnalyzer:
    def __init__(self, text):
        # Clean text
        text = text.lower()
        text = re.findall(r'\b\w+\b', text)
        self.words = text

    def word_frequency(self):
        return Counter(self.words)

    def top_words(self, n=5):
        return Counter(self.words).most_common(n)

    def word_count(self, word):
        return self.words.count(word.lower())