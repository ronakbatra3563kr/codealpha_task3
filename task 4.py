import csv
from textblob import TextBlob

input_file = "quotes_dataset.csv"
output_file = "quotes_sentiment_analysis.csv"

with open(input_file, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    results = []

    for row in reader:
        quote = row["Quote"]
        author = row["Author"]
        tags = row["Tags"]

        analysis = TextBlob(quote)
        polarity = analysis.sentiment.polarity

        if polarity > 0:
            sentiment = "Positive"
        elif polarity < 0:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        results.append({
            "Quote": quote,
            "Author": author,
            "Tags": tags,
            "Polarity": polarity,

            "Sentiment": sentiment
        })

with open(output_file, "w", newline="", encoding="utf-8") as file:
    fieldnames = ["Quote", "Author", "Tags", "Polarity", "Sentiment"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(results)

print("Sentiment analysis completed.")
print("Output saved as quotes_sentiment_analysis.csv")
