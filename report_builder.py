from datetime import datetime, timezone


def _timestamp():
    """
    מחזיר חותמת זמן קריאה (UTC)
    """
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def build_main_report(news_items):
    """
    דוח מייל ראשון:
    - כולל שורת סטטוס
    - קצר ביום שקט
    - תמיד עם Timestamp
    """

    ts = _timestamp()

    # ===== כותרת =====
    html = "<h1>📈 סריקת בוקר – S&P 500</h1>"
    html += f"<p><i>Scan time: {ts}</i></p>"

    # ===== יום שקט =====
    if not news_items:
        html += "<hr>"
        html += "<h2>🟡 Status</h2>"
        html += (
            "<p>"
            "יום מסחר רגיל. לא זוהו חדשות אנליסטים, "
            "מהלכי שוק חריגים או אירועים מהותיים."
            "</p>"
        )
        return html

    # ===== יש אירועים =====
    html += "<hr>"
    html += "<h2>🟢 Status</h2>"
    html += "<p>זוהו אירועים רלוונטיים במהלך המסחר.</p>"

    html += "<h2>📰 חדשות / מהלכי שוק</h2>"

    for n in news_items:
        ticker = n.get("ticker", "UNKNOWN")
        title = n.get("title", "No description")
        source = n.get("source", "")
        display = n.get("display", ticker)

        html += (
            f"<p>"
            f"<b>{display}</b><br>"
            f"{title}<br>"
            f"<i>{source}</i>"
            f"</p>"
        )

    return html


def build_transition_report(crosses):
    """
    דוח מייל שני – חציות MA150 בלבד
    """
    ts = _timestamp()

    html = "<h1>🚀 חציות MA150 – היום</h1>"
    html += f"<p><i>Scan time: {ts}</i></p>"

    html += (
        "<p>"
        "הרשימה כוללת אך ורק מניות שסגרו היום מעל MA150 "
        "לאחר שהיו מתחת לממוצע ביום המסחר הקודם."
        "</p>"
    )

    for c in crosses:
        html += f"<p><b>{c}</b></p>"

    return html