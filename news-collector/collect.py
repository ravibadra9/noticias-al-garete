"""Puerto Rico news collector (RSS + news sitemaps + Google News fallback + NWS).

  python collect.py            # pichle 24 ghante
  python collect.py --hours 12

Output: output/<YYYY-MM-DD>/news.md (padhne ke liye) aur news.json (automation ke liye)
"""
import argparse, gzip, html, json, re, sys, time, unicodedata, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

AST = timezone(timedelta(hours=-4))
UA = {"User-Agent": "news-feed-reader"}


def gnews(domain):
    return f"https://news.google.com/rss/search?q=site:{domain}+when:2d&hl=es-419&gl=PR&ceid=PR:es-419"


# har source: URLs order mein try hote hain, pehla jo news de wahi use hota hai
SOURCES = {
    "Primera Hora": ["https://www.primerahora.com/arc/outboundfeeds/news-sitemap-index?outputType=xml", gnews("primerahora.com")],
    "El Nuevo Dia": ["https://www.elnuevodia.com/arc/outboundfeeds/news-sitemap-index?outputType=xml", gnews("elnuevodia.com")],
    "Metro PR": ["https://www.metro.pr/arc/outboundfeeds/rss/"],
    "Telemundo PR": ["https://www.telemundopr.com/?rss=y", "https://www.telemundopr.com/sitemap-news.xml"],
    "NotiCel": ["https://www.noticel.com/feed/", "https://noticel.com/sitemap.rss", gnews("noticel.com")],
    "El Vocero": ["https://www.elvocero.com/tncms/sitemap/editorial.xml", gnews("elvocero.com")],
    "WAPA": [gnews("wapa.tv")],
    "TeleOnce": ["https://teleonce.com/news-sitemap.xml", gnews("teleonce.com")],
    "Radar Boricua": ["https://radarboricua.com/news-sitemap.xml", gnews("radarboricua.com")],
    "Periodico La Perla": [gnews("periodicolaperla.com")],
    "La Voz Digital": ["https://lavozdigitalpr.com/feed/", gnews("lavozdigitalpr.com")],
    "Victoria 840": ["https://www.victoria840.com/wp-json/wp/v2/posts?per_page=50", gnews("victoria840.com")],
    "Foro Noticioso": ["https://foronoticioso.com/feed/", gnews("foronoticioso.com")],
}

POLICIACA = r"""polici|arrest|asesin|homicid|balea|balacera|tiros?\b|disparo|herid|muere|murio|muert|fallec|accident|choc|choque
|atropell|robo|roban|asalt|hurto|fraude|drogas|sustancias|armas?\b|fianza|carcel|prision|tribunal|juez|jueza|acusa|cargos|radica
|violencia|maltrato|agredi|agresion|amenaz|incendio|explos|masacre|cadaver|sospechos|fbi|operativo|desaparec|secuestr|crimen|ahog"""
POLICIACA = re.compile(POLICIACA.replace("\n", ""))
WEATHER = re.compile(r"\b(el tiempo|lluvias?|aguaceros?|oleaje|marejada|inundaci|meteorolog|huracan|tormenta|vientos?|resacas?)")


def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25) as r:
        data = r.read()
    return gzip.decompress(data) if data[:2] == b"\x1f\x8b" else data


def parse_date(s):
    if not s:
        return None
    s = s.strip()
    try:
        d = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        try:
            d = parsedate_to_datetime(s)
        except (ValueError, TypeError):
            return None
    return d if d.tzinfo else d.replace(tzinfo=AST)


def local(tag):
    return tag.rsplit("}", 1)[-1].lower()


def read_feed(url, depth=0):
    raw = fetch(url)
    if "/wp-json/" in url:
        return [{"title": html.unescape(p["title"]["rendered"]).strip(), "url": p["link"], "date": parse_date(p["date_gmt"] + "+00:00"),
                 "summary": re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(p["excerpt"]["rendered"]))).strip()[:400]}
                for p in json.loads(raw)]
    start = raw.find(b"<?xml")
    root = ET.fromstring(raw[start:] if start > 0 else raw.lstrip(b"\xef\xbb\xbf \r\n\t"))
    if local(root.tag) == "sitemapindex" and depth == 0:
        out = []
        for loc in [e.text.strip() for e in root.iter() if local(e.tag) == "loc" and e.text][:4]:
            out += read_feed(loc, 1)
        return out
    out = []
    for node in root.iter():
        if local(node.tag) not in ("item", "entry", "url"):
            continue
        f = {}
        for e in node.iter():
            k = local(e.tag)
            if k == "loc" and "loc" in f:
                continue
            if k == "link" and not (e.text or "").strip():
                f.setdefault("link", e.get("href", ""))
            elif (e.text or "").strip():
                f.setdefault(k, e.text.strip())
        link = f.get("link") or f.get("loc") or ""
        title = f.get("title")
        if not title and link:  # sitemap bina title ke: slug se
            parts = [p for p in urllib.parse.urlparse(link).path.split("/") if p and not p.startswith("article_")]
            title = parts[-1].replace(".html", "").replace("-", " ") if parts else ""
        date = parse_date(f.get("pubdate") or f.get("publication_date") or f.get("published") or f.get("date") or f.get("lastmod"))
        summary = re.sub(r"<[^>]+>", " ", html.unescape(f.get("description") or f.get("summary") or ""))
        if title and link and date:
            if "news.google.com" in url:
                title = re.sub(r"\s+-\s+[^-]+$", "", title)
                summary = ""
            out.append({"title": html.unescape(title).strip(), "url": link, "date": date,
                        "summary": re.sub(r"\s+", " ", summary).strip()[:400]})
    return out


def collect_source(name, urls, since):
    errors = []
    for url in urls:
        for attempt in (1, 2):
            try:
                items = read_feed(url)
                if items:
                    fresh = [dict(i, source=name) for i in items if i["date"] >= since]
                    if not fresh:
                        errors.append(f"{url}: koi nayi news nahi")
                        break
                    via = "Google News" if "news.google" in url else "direct"
                    return name, fresh, via
                errors.append(f"{url}: 0 items")
                break
            except Exception as ex:
                errors.append(f"{url}: {type(ex).__name__} {ex}")
                if getattr(ex, "code", None) != 429:
                    break
                time.sleep(5)
    return name, [], "FAILED: " + " | ".join(errors)


def words(t):
    t = unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()
    return {w[:6] for w in re.findall(r"[a-z0-9]+", t) if len(w) > 3}


def cluster(items):
    groups = []
    for it in sorted(items, key=lambda x: x["date"]):
        w = words(it["title"])
        best, score = None, 0.0
        for g in groups:
            for ow in g["words"]:
                common = len(w & ow)
                s = common / max(1, len(w | ow))
                if common >= 3 and s > score:
                    best, score = g, s
        if best and score >= 0.3:
            if not any(x["url"] == it["url"] for x in best["items"]):
                best["items"].append(it)
                best["words"].append(w)
        else:
            groups.append({"items": [it], "words": [w]})
    out = []
    for g in groups:
        its = g["items"]
        text = " ".join(i["title"] for i in its)
        plain = unicodedata.normalize("NFKD", text.lower()).encode("ascii", "ignore").decode()
        kind = "policiaca" if POLICIACA.search(plain) else "tiempo" if WEATHER.search(plain) else "otras"
        out.append({"title": max((i["title"] for i in its), key=len), "kind": kind,
                    "sources": sorted({i["source"] for i in its}), "latest": max(i["date"] for i in its), "items": its})
    return sorted(out, key=lambda c: (len(c["sources"]), c["latest"]), reverse=True)


def nws():
    try:
        d = json.loads(fetch("https://api.weather.gov/alerts/active?area=PR"))
        return [{"event": p["event"], "area": p["areaDesc"], "headline": p.get("headline")} for p in (f["properties"] for f in d["features"])]
    except Exception as ex:
        return [{"event": "NWS fetch failed", "area": "", "headline": str(ex)}]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=24)
    hours = ap.parse_args().hours
    now = datetime.now(AST)
    since = now - timedelta(hours=hours)
    items, status = [], {}
    with ThreadPoolExecutor(6) as ex:
        for name, got, via in ex.map(lambda kv: collect_source(*kv, since), SOURCES.items()):
            items += got
            status[name] = {"count": len(got), "via": via}
            print(f"{name:20} {len(got):4}  {via}")
    groups = cluster(items)
    alerts = nws()
    out = Path(__file__).resolve().parent / "output" / now.strftime("%Y-%m-%d")
    out.mkdir(parents=True, exist_ok=True)
    data = {"generated": now.isoformat(), "hours": hours, "sources": status, "weather_alerts": alerts,
            "stories": [{**g, "latest": g["latest"].astimezone(AST).isoformat(),
                         "items": [{**i, "date": i["date"].astimezone(AST).isoformat()} for i in g["items"]]} for g in groups]}
    (out / "news.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    md = [f"# Puerto Rico news: {now:%d %b %Y, %I:%M %p} PR time (pichle {hours:g} ghante)", "",
          f"{len(items)} articles, {len(groups)} alag stories", "", "| Source | Articles | Kaise |", "|---|---|---|"]
    md += [f"| {k} | {v['count']} | {v['via']} |" for k, v in status.items()]
    for kind, label in [("policiaca", "Policiacas"), ("tiempo", "Tiempo"), ("otras", "Otras")]:
        sel = [g for g in groups if g["kind"] == kind]
        md += ["", f"## {label} ({len(sel)})", ""]
        for n, g in enumerate(sel, 1):
            t = min(g["items"], key=lambda i: i["date"])["date"].astimezone(AST)
            links = " · ".join(f"[{i['source']}]({i['url']})" for i in g["items"])
            md.append(f"{n}. **{g['title']}** ({t:%d %b %I:%M %p}) {links}")
    md += ["", "## NWS alerts, Puerto Rico", ""] + [f"- **{a['event']}**: {a['headline']} ({a['area']})" for a in alerts]
    (out / "news.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    kinds = {k: sum(g["kind"] == k for g in groups) for k in ("policiaca", "tiempo", "otras")}
    print(f"\n{len(items)} articles -> {len(groups)} stories {kinds}, {len(alerts)} NWS alerts\n{out / 'news.md'}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
