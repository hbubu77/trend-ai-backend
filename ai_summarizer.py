import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("AIzaSyC-X13dLjA5K1ndjB0QKj_R3qiEc9Ba0Qo"))

def summarize(trend_info, topic):
    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=f"""
            You are a trend analysis expert.
            Topic: {topic}
            Data: {trend_info}

            Explain the current trends clearly and concisely.
            """
        )
        return response.text
    except Exception as e:
        return (
            f"{topic} is currently gaining attention. "
            f"{trend_info}. This indicates growing relevance "
            "based on recent activity."
        )
