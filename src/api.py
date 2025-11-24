import requests

BASE = "https://public.api.openprocurement.org/api/2.5"


def get_tenders_page(offset=None):
    """Получить страницу с id тендеров."""
    url = f"{BASE}/tenders"
    params = {"offset": offset} if offset else {}
    r = requests.get(url, params=params, timeout=20)
    r.raise_for_status()
    return r.json()


def get_tender_details(tender_id):
    """Получить весь тендер."""
    url = f"{BASE}/tenders/{tender_id}"
    r = requests.get(url, timeout=20)
    r.raise_for_status()
    return r.json()["data"]
