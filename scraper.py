from urllib.parse import quote

import requests
from bs4 import BeautifulSoup


def scrape_topic(topic):
    """Return the opening paragraphs of the topic's Wikipedia article,
    or an empty string when there is no such article."""
    url = "https://en.wikipedia.org/wiki/" + quote(topic.strip().replace(" ", "_"), safe="")
    response = requests.get(
        url, headers={"User-Agent": "AI-Learning-Assistant/1.0"}, timeout=15
    )
    if response.status_code == 404:
        return ""
    response.raise_for_status()

    paragraphs = BeautifulSoup(response.text, "html.parser").find_all("p")
    return "".join(p.get_text() for p in paragraphs[:10])
