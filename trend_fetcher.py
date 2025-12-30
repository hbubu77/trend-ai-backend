from pytrends.request import TrendReq
from pytrends.exceptions import TooManyRequestsError
import time

def get_trends(topic):
    try:
        pytrends = TrendReq(hl='en-US', tz=330)
        time.sleep(5)  # IMPORTANT: slow down requests
        pytrends.build_payload([topic], timeframe='now 7-d')
        data = pytrends.interest_over_time()

        if data.empty:
            return "No significant trend data found."

        recent = data[topic].iloc[-1]
        previous = data[topic].iloc[0]

        if recent > previous:
            return f"Interest in {topic} is increasing rapidly."
        else:
            return f"Interest in {topic} is stable."

    except TooManyRequestsError:
        return f"Google Trends rate-limited this request for {topic}. Using fallback analysis."
