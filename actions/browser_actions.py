import webbrowser
from urllib.parse import quote_plus


def open_site(site: str) -> str:
    mappings = {
        "youtube": "https://www.youtube.com",
        "google": "https://www.google.com",
        "github": "https://github.com",
        "linkedin": "https://www.linkedin.com",
        "myupscmentor": "https://myupscmentor.life",
        "myupscmentor.life": "https://myupscmentor.life",
    }
    target = mappings.get(site.lower().strip())
    if not target:
        if site.startswith("http://") or site.startswith("https://"):
            target = site
        else:
            target = f"https://{site}"
    webbrowser.open(target)
    return f"Opening {site}."


def search_google(query: str) -> str:
    webbrowser.open(f"https://www.google.com/search?q={quote_plus(query)}")
    return f"Searching Google for {query}."


def search_youtube(query: str) -> str:
    webbrowser.open(f"https://www.youtube.com/results?search_query={quote_plus(query)}")
    return f"Searching YouTube for {query}."
