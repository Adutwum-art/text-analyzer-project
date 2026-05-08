from text_analyzer import TextAnalyzer

# # Example customer review text for testing
text = "This product is reliable and very reliable. Delivery is slow but the product is good and reliable."

analyzer = TextAnalyzer(text)

print("Top 5 words:")
print(analyzer.top_words())

print("\nCount of 'reliable':")
print(analyzer.word_count("reliable"))