from scanner import (
    scan_analyst_marketbeat,
    scan_market_movers,
    scan_us_market_news,
)
from technicals import classify_trend
from report_builder import build_main_report, build_transition_report
from mailer import send_email
from config import TO_EMAIL
import csv


def load_sp500_map():
    """
    קריאה עמידה של sp500.csv לפי מיקום עמודות:
    0 = ticker, 1 = name, 2 = sector
    """
    mapping = {}

    with open("sp500.csv", encoding="utf-8") as f:
        reader = csv.reader(f, delimiter="|")
        for row in reader:
            if len(row) < 3:
                continue

            ticker = row[0].strip().upper()
            name = row[1].strip()
            sector = row[2].strip()

            # דילוג על כותרת אם קיימת
            if ticker.lower() in ("symbol", "ticker"):
                continue

            mapping[ticker] = {
                "name": name,
                "sector": sector
            }

    return mapping


# ===== טעינת S&P 500 =====
SP500_MAP = load_sp500_map()
TICKERS = list(SP500_MAP.keys())


# ===== מייל ראשון: עדיפות → Analyst → Movers → US Market =====
news_items = scan_analyst_marketbeat(TICKERS)

if not news_items:
    news_items = scan_market_movers(TICKERS)

if not news_items:
    news_items = scan_us_market_news()

# תצוגה עם שם חברה + סקטור אם יש
for item in news_items:
    if item["ticker"] in SP500_MAP:
        info = SP500_MAP[item["ticker"]]
        item["display"] = f"{item['ticker']} – {info['name']} ({info['sector']})"
    else:
        item["display"] = item["ticker"]

send_email(
    subject="📈 סריקת בוקר – S&P 500 | 08:00",
    html_body=build_main_report(news_items),
    to_email=TO_EMAIL,
)


# ===== מייל שני: חציות MA150 אמיתיות בלבד =====
crosses = []

for t in TICKERS:
    if classify_trend(t) == "CROSS_150":
        info = SP500_MAP.get(t, {})
        crosses.append(f"{t} – {info.get('name','')} ({info.get('sector','')})")

if crosses:
    send_email(
        subject="🚀 חציות MA150 – היום",
        html_body=build_transition_report(crosses),
        to_email=TO_EMAIL,
    )