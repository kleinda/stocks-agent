import yfinance as yf
import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import feedparser
import contextlib
import io
import warnings


LOOKBACK_DAYS = 2
MARKETBEAT_UPGRADES_URL = "https://www.marketbeat.com/ratings/upgrades/"
YAHOO_US_NEWS_RSS = "https://finance.yahoo.com/news/rssindex"


# =========================================================
# Analyst News – MarketBeat (US ONLY, S&P 500 ONLY)
# =========================================================
def scan_analyst_marketbeat(tickers):
    sp500_set = set(t.upper() for t in tickers)
    results = []
    cutoff = datetime.utcnow() - timedelta(days=LOOKBACK_DAYS)

    try:
        r = requests.get(MARKETBEAT_UPGRADES_URL, timeout=10)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")

        table = soup.find("table")
        if not table:
            return results

        for row in table.find_all("tr"):
            cols = [c.get_text(strip=True) for c in row.find_all("td")]
            if len(cols) < 5:
                continue

            ticker = cols[0].upper().replace(".", "-")

            # ❌ חסימת ADR / זרים
            if ticker.endswith("Y") or "-" in ticker:
                continue

            if ticker not in sp500_set:
                continue

            try:
                event_date = datetime.strptime(cols[2], "%m/%d/%Y")
            except Exception:
                continue

            if event_date < cutoff:
                continue

            firm = cols[1]
            action = cols[3]

            results.append({
                "ticker": ticker,
                "title": f"{action} by {firm}",
                "source": "MarketBeat – Analyst Upgrades (US)",
                "type": "Analyst News",
            })

    except Exception:
        pass

    return results


# =========================================================
# Market Movers – Fallback
# =========================================================
def scan_market_movers(tickers, top_n=5):
    movers = []

    for raw_ticker in tickers:
        try:
            ticker = raw_ticker.upper().replace(".", "-")

            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    data = yf.download(
                        ticker,
                        period="5d",
                        interval="1d",
                        auto_adjust=True,
                        progress=False,
                    )

            if data is None or data.empty or len(data) < 2:
                continue

            last = data.iloc[-1]
            prev = data.iloc[-2]

            price_change = ((last["Close"].item() - prev["Close"].item()) / prev["Close"].item()) * 100
            avg_volume = data["Volume"].iloc[:-1].mean().item()
            if avg_volume == 0:
                continue

            volume_ratio = last["Volume"].item() / avg_volume

            movers.append({
                "ticker": ticker,
                "price_change": price_change,
                "volume_ratio": volume_ratio,
            })

        except Exception:
            continue

    movers = sorted(movers, key=lambda x: abs(x["price_change"]), reverse=True)[:top_n]

    return [
        {
            "ticker": m["ticker"],
            "title": f"Price {m['price_change']:.1f}%, Volume x{m['volume_ratio']:.1f}",
            "source": "Market activity",
            "type": "Market Move",
        }
        for m in movers
    ]


# =========================================================
# US Market News – Yahoo Finance (Context Fallback)
# =========================================================
def scan_us_market_news(limit=5):
    results = []
    feed = feedparser.parse(YAHOO_US_NEWS_RSS)

    for entry in feed.entries[:limit]:
        results.append({
            "ticker": "US Market",
            "title": entry.title,
            "source": "Yahoo Finance – US Market",
            "type": "Market News",
        })

    return results
