import pandas as pd

# מקור נתונים עדכני (GitHub שמתבסס על Wikipedia)
url = "https://raw.githubusercontent.com/datasets/s-and-p-500-companies/master/data/constituents.csv"

# קריאה
df = pd.read_csv(url)

# בחירת עמודות
df = df[["Symbol", "Security", "GICS Sector"]]

# שמירה לקובץ TXT בלי כותרות
df.to_csv("sp500_full.txt", index=False, header=False)

print("✔ הקובץ נוצר בהצלחה: sp500_full.txt")