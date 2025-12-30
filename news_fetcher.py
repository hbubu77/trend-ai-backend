import feedparser
from urllib.parse import quote

TECH_KEYWORDS = [
    "ai", "artificial intelligence", "machine learning",
    "deep learning", "data science", "blockchain",
    "openai", "google", "microsoft",
    "chatgpt", "llm", "generative ai"
]

ENTITY_HINTS = [
    "band", "singer", "artist", "group",
    "company", "corp", "inc", "ltd"
]

def is_tech_topic(topic):
    topic_lower = topic.lower()
    return any(keyword in topic_lower for keyword in TECH_KEYWORDS)

def is_likely_entity(topic):
    words = topic.split()
    # Short proper-noun-like phrases
    return (
        topic.istitle() or
        topic.isupper() or
        (len(words) <= 3 and all(w[0].isupper() for w in words))
    )

def get_recent_news(topic):
    topic_clean = topic.strip()

    # 🔹 Decide query strategy
    if is_tech_topic(topic_clean):
        query = f'"{topic_clean}" OR AI OR technology'
        strict_filter = False

    elif is_likely_entity(topic_clean):
        query = f'"{topic_clean}"'
        strict_filter = True

    else:
        # Abstract / general topics
        query = f'"{topic_clean}"'
        strict_filter = False

    encoded_query = quote(query)

    rss_url = (
        f"https://news.google.com/rss/search?q={encoded_query}"
        "&hl=en-IN&gl=IN&ceid=IN:en"
    )

    feed = feedparser.parse(rss_url)

    news_list = []
    for entry in feed.entries:
        title = entry.get("title", "")

        # 🔥 Apply strict filtering ONLY for entities
        if strict_filter and topic_clean.lower() not in title.lower():
            continue

        news_list.append({
            "title": title,
            "source": entry.get("source", {}).get("title", "Google News"),
            "url": entry.get("link", "#")
        })

        if len(news_list) == 10:
            break

    return news_list
