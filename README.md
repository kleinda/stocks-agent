תיאור כללי
סוכן אוטומטי לשידור בוקר (08:00) הסורק מניות S&P 500 ומפיק מיילים מבוססי‑Signal בלבד.
המיקוד הוא באירועים אמיתיים ולא ברעש שוק.
אין שימוש ב‑EARLY, TREND או אינדיקטורים קצרים.
יש שימוש ב‑חדשות אנליסטים אמיתיות ובחציות MA150 טריות.

מה המערכת עושה
מייל ראשון – מצב שוק (נשלח תמיד)
כולל:

חדשות אנליסטים (MarketWatch – Analyst Actions RSS)
אם אין חדשות: Market Movers (Fallback)

מייל שני – Signal (נשלח רק אם יש אירוע)
כולל:

מניות שחצו היום את MA150 (CROSS_150)

אין שליחת מייל אם אין חציה.

Signal מרכזי
CROSS_150
מניה נכללת אם:

מחיר סגירה היום מעל MA150
מחיר סגירה אתמול היה מתחת או שווה MA150

זהו אירוע נקודתי (החציה עצמה), לא אישור מגמה.

מקורות מידע


חדשות אנליסטים:
MarketWatch – Analyst Actions RSS
נבחר במקום Yahoo Finance מאחר ו‑Yahoo אינו אמין לשדרוגי אנליסטים.


Market Movers:
שינוי מחיר יומי משמעותי + נפח חריג (Fallback בלבד).


נתוני מחירים:
Yahoo Finance באמצעות yfinance.



מדיניות Retry ושקט

Retry אחד בלבד.
רק עבור זיהוי חציית MA150 (אירוע קריטי).
אין Retry עבור חדשות או Market Movers.
Timeouts / שגיאות רשת:

מושתקים
אינם מפילים את הסקריפט
המיילים ממשיכים להישלח.




מבנה הפרויקט
Stocks_agent/
├── main.py – חיבור כל הרכיבים והרצת הזרימה
├── scanner.py – חדשות (RSS) + Market Movers
├── technicals.py – זיהוי חציות MA150 (עם Retry ממוקד)
├── report_builder.py – בניית גוף המיילים
├── mailer.py – שליחת מייל (SMTP)
├── config.py – הגדרות (מיילים, סיסמאות)
├── sp500.txt – רשימת טיקרים (שורה = מניה)
├── requirements.txt – תלות ספריות Python
└── PROJECT.md – מסמך זה

התקנה
דרישות מוקדמות

Python 3.10 ומעלה
חיבור לאינטרנט
חשבון Gmail עם App Password

התקנת ספריות
מתוך תיקיית הפרויקט:
python -m pip install -r requirements.txt

הגדרת שליחת מייל
בקובץ config.py:
SENDER_EMAIL = "yourgmail@gmail.com"
APP_PASSWORD = "gmail_app_password"
TO_EMAIL = "destination@gmail.com"
יש להשתמש ב‑App Password (לא בסיסמת Gmail רגילה).

הרצה ידנית (בדיקה)
python main.py
תוצאה צפויה:

מייל ראשון נשלח תמיד
מייל שני נשלח רק אם קיימת חציית MA150 באותו יום


אוטומציה
ניתן להריץ באמצעות:

Windows Task Scheduler
או cron (Linux / macOS)

הפקודה להרצה:
python main.py
שעה מומלצת:
08:00

תפעול יומי (RUNBOOK)

מייל ראשון ללא אירועים: תקין (שוק שקט).
מייל שני לא נשלח: תקין (אין חציית MA150 היום).
בעיות Yahoo / Timeouts: מטופל בשקט, לא נחשב כשל.

בדיקת בריאות:
python main.py
אם המייל נשלח – המערכת תקינה.

תובנות מצטברות (INSIGHTS)

חציות MA150 עם GAP גדול נוטות להיכשל.
חציה במקביל לשדרוג אנליסטים = איכות גבוהה יותר.
ימים שקטים הם מידע, לא שגיאת מערכת.


מה הוסר במכוון

EARLY
TREND
RSI / MACD
חיזוי עתידי

המיקוד הוא באירוע חד ובר‑פעולה, לא בניתוח מורכב.

עיקרון מנחה
עדיף Signal נדיר מאשר רעש יומי.
עדיף מייל שקט מאשר מייל שקרי.

סטטוס
המערכת:

יציבה
שקטה
מתאימה לפרודקשן
ניתנת להרחבה בצורה מבוקרת

התקנה על מחשב חדש (Fresh Install / מחשב אחר)
סעיף זה מסביר כיצד לשחזר ולהפעיל את הפרויקט על מחשב חדש או נוסף,
ללא תלות בסביבה הקודמת.
שלב 1 – התקנת Python

התקן Python גרסה 3.10 ומעלה
בזמן ההתקנה סמן:
Add Python to PATH

בדיקה:
python --version

שלב 2 – העתקת הפרויקט
העתק את כל תיקיית הפרויקט למחשב החדש, כולל כל הקבצים:
Stocks_agent/
main.py
scanner.py
technicals.py
report_builder.py
mailer.py
config.py
sp500.txt
requirements.txt
PROJECT.md
המבנה חייב להישאר זהה.

שלב 3 – התקנת ספריות (פעם אחת בלבד)
פתח Terminal / PowerShell בתוך תיקיית הפרויקט והרץ:
python -m pip install -r requirements.txt
פעולה זו מתקינה:

yfinance
feedparser
pandas
requests


שלב 4 – הגדרת מייל
פתח את הקובץ config.py ועדכן:
SENDER_EMAIL = "yourgmail@gmail.com"
APP_PASSWORD = "gmail_app_password"
TO_EMAIL = "destination@gmail.com"
אם זה מחשב חדש – אין צורך בשינוי קוד, רק פרטי מייל.

שלב 5 – בדיקה
מהתיקייה הראשית של הפרויקט:
python main.py
אם מתקבלים מיילים:

המערכת הותקנה בהצלחה
אין צורך בפעולות נוספות


שלב 6 – אוטומציה (רשות)
במידה ורוצים שידור יומי אוטומטי:

Windows: Task Scheduler
Linux / macOS: cron

פקודת ההרצה תמיד זהה:
python main.py

הערות חשובות

אין תלות במחשב המקורי
אין צורך בגיבויים מיוחדים
requirements.txt הוא מקור האמת לספריות
אם המייל נשלח – המערכת תקינה


בדיקת תקינות מהירה
אם יש ספק כלשהו:
python main.py
וקבלת מייל = הכול עובד.