from flask import Flask, request, jsonify
from news_fetcher import get_recent_news
from ai_summarizer import summarize

app = Flask(__name__)

@app.route("/trend", methods=["POST"])
def trend():
    data = request.get_json()
    topic = data.get("topic")

    # 1. Get news
    news = get_recent_news(topic)

    # 2. Prepare text for AI summary
    if news:
        news_text = " | ".join([n["title"] for n in news])
    else:
        news_text = f"No major recent news found for {topic}."

    # 3. Generate summary
    summary = summarize(news_text, topic)

    return jsonify({
        "recent_news": news,
        "trend_summary": summary
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False, threaded=True)

