"""Refresh the teaching paper desk using Europe PMC's public search API."""
import html
import json
import re
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
DESK = ROOT / "papers" / "README.md"
IST = timezone(timedelta(hours=5, minutes=30))
API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"


def fetch(day):
    start = day - timedelta(days=89)
    query = (
        '(TITLE_ABS:"budding yeast" OR TITLE_ABS:"Saccharomyces cerevisiae") '
        'AND (TITLE_ABS:telomere OR TITLE_ABS:telomerase OR TITLE_ABS:telomeres) '
        f'AND SRC:MED AND OPEN_ACCESS:Y AND FIRST_PDATE:[{start} TO {day}] '
        'sort_date:y'
    )
    params = urlencode(dict(query=query, format="json", pageSize=25))
    with urlopen(f"{API}?{params}", timeout=30) as response:
        return json.load(response)


def render(payload, day):
    count = payload["hitCount"]
    rows = payload["resultList"]["result"]
    if type(count) is not int or count < 0 or not isinstance(rows, list) or len(rows) != min(count, 25):
        raise ValueError("Incomplete search response")
    lines = ["# Paper desk", "", f"Last successful check (India): {day}", "",
             f"{count} indexed matches in the 90-day window. Showing up to 25 newest first.",
             "Scope: open-access MED records on budding yeast telomeres and telomerase.", "",
             "[Read the worked journal club](../study/journal-club.md)", ""]
    seen = set()
    for row in rows:
        pmid = row["id"]
        if row["source"] != "MED" or not re.fullmatch(r"[0-9]+", pmid):
            raise ValueError("Unexpected source or identifier")
        if pmid in seen:
            continue
        seen.add(pmid)
        title = " ".join(html.unescape(re.sub(r"<[^>]+>", "", row["title"])).split())
        if not title:
            raise ValueError("Missing title")
        title = re.sub(r"([^\w\s])", r"\\\1", title)
        date = row.get("firstPublicationDate") or row["pubYear"]
        lines.append(f"- {date} · [{title}](https://europepmc.org/article/MED/{pmid})")
    if not rows:
        lines.append("No papers matched this search window.")
    return "\n".join(lines) + "\n"


def refresh(path=DESK, fetcher=fetch, pause=time.sleep, day=None):
    day = day or datetime.now(IST).date()
    marker = f"Last successful check (India): {day}"
    if path.exists() and marker in path.read_text().splitlines():
        return
    for attempt in range(3):
        try:
            content = render(fetcher(day), day)
            break
        except (OSError, ValueError, KeyError, TypeError):
            if attempt == 2:
                raise
            pause(5 * 2 ** attempt)
    temp = path.with_suffix(".tmp")
    temp.write_text(content, encoding="utf-8")
    temp.replace(path)


if __name__ == "__main__":
    refresh()
