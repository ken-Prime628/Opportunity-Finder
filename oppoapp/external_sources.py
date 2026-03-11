import requests
from bs4 import BeautifulSoup


def fetch_remotive(search_term=None, limit=8):
    url = "https://remotive.com/api/remote-jobs"
    params = {"search": search_term} if search_term else {}
    try:
        r = requests.get(url, params=params, timeout=6)
        r.raise_for_status()
        jobs = r.json().get("jobs", [])[:limit]
        results = []
        for job in jobs:
            title = job.get("title")
            org = job.get("company_name")
            loc = job.get("candidate_required_location") or "Remote"
            category = "internship" if "intern" in (title or "").lower() else "job"
            results.append(
                {
                    "title": title,
                    "organization": org,
                    "location": loc,
                    "deadline": None,
                    "category": category,
                    "description": (job.get("description") or "")[:400],
                    "application_link": job.get("url"),
                    "source": "remotive.com",
                }
            )
        return results
    except Exception:
        return []


def fetch_devpost(limit=6):
    url = "https://devpost.com/hackathons.rss"
    try:
        r = requests.get(url, timeout=6)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "xml")
        items = soup.find_all("item")[:limit]
        results = []
        for it in items:
            results.append(
                {
                    "title": it.title.text,
                    "organization": "Devpost",
                    "location": "Remote/Hybrid",
                    "deadline": None,
                    "category": "hackathon",
                    "description": it.description.text[:400] if it.description else "",
                    "application_link": it.link.text,
                    "source": "devpost.com",
                }
            )
        return results
    except Exception:
        return []


def fetch_scholarships(limit=6):
    url = "https://opportunitiescorners.info/category/scholarships/"
    try:
        r = requests.get(url, timeout=6, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        cards = soup.select("article")[:limit]
        results = []
        for c in cards:
            title_el = c.select_one("h2.entry-title a")
            if not title_el:
                continue
            title = title_el.text.strip()
            link = title_el.get("href")
            desc_el = c.select_one("div.entry-summary")
            desc = desc_el.text.strip() if desc_el else ""
            results.append(
                {
                    "title": title,
                    "organization": "Various",
                    "location": "Global",
                    "deadline": None,
                    "category": "scholarship",
                    "description": desc[:400],
                    "application_link": link,
                    "source": "opportunitiescorners.info",
                }
            )
        return results
    except Exception:
        return []


def harvest_external(search=None, category=None, location=None, limit=50):
    data = []
    data += fetch_remotive(search_term=search, limit=limit)
    data += fetch_devpost(limit=min(10, limit))
    data += fetch_scholarships(limit=min(10, limit))

    if category:
        data = [d for d in data if d.get("category") == category]
    if location:
        data = [d for d in data if location.lower() in (d.get("location") or "").lower()]

    # keep only items with links and titles
    data = [d for d in data if d.get("application_link") and d.get("title")]

    # trim to requested limit
    return data[:limit]
