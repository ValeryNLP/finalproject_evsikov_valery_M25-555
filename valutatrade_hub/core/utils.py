from datetime import datetime, timedelta

from valutatrade_hub.constants import RATES_TTL
from valutatrade_hub.infra.database import DatabaseManager

db = DatabaseManager()

def is_fresh(ts_str):
    if not ts_str or ts_str == "неизвестно":
        return False
    try:
        ts_api = datetime.fromisoformat(ts_str)
        now_local = datetime.now()
        now_utc = now_local - timedelta(hours=2)
        return now_utc - ts_api < timedelta(seconds=RATES_TTL)
    except Exception as e:
        print(f"Ошибка парсинга времени: {e}")
        return False