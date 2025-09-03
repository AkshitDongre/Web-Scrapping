from flask import Flask, jsonify
from flask_cors import CORS
import scraper

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "✅ Flask Backend Running! Visit /tweets to see scraped tweets."

@app.route("/tweets")
def get_tweets():
    df = scraper.scrape_tweets(limit=20)
    return jsonify(df.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(debug=True)
