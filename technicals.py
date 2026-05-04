import yfinance as yf
from datetime import datetime
import contextlib
import io
import warnings


def safe_download_with_retry(ticker):
    for _ in (1, 2):
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    data = yf.download(
                        ticker,
                        period="9mo",
                        interval="1d",
                        auto_adjust=True,
                        progress=False,
                    )
            if data is not None and not data.empty:
                return data
        except Exception:
            pass
    return None


def classify_trend(ticker):
    data = safe_download_with_retry(ticker.replace(".", "-"))
    if data is None or len(data) < 151:
        return None

    # ✅ אם אין יום מסחר חדש – אין CROSS
    last_bar_date = data.index[-1].date()
    today_utc = datetime.utcnow().date()
    if last_bar_date < today_utc:
        return None

    close = data["Close"]
    ma150 = close.rolling(150).mean()

    close_today = close.iloc[-1].item()
    close_yesterday = close.iloc[-2].item()
    ma150_today = ma150.iloc[-1].item()
    ma150_yesterday = ma150.iloc[-2].item()

    if close_today > ma150_today and close_yesterday <= ma150_yesterday:
        return "CROSS_150"

    return None