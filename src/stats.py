from datetime import datetime, timedelta
from api import get_tenders_page, get_tender_details


def get_cpv_stats(cpv_code: str, months: int, limit: int = 10000):
    """Формирует статистику по тендерам с фильтрами."""
    today = datetime.utcnow()
    date_from = today - timedelta(days=30 * months)

    offset = None
    results = []

    while True:
        page = get_tenders_page(offset)

        for t in page["data"]:
            # фильтр по дате
            mod = datetime.fromisoformat(t["dateModified"].replace("Z", "+00:00"))
            if mod < date_from:
                return results

            tender = get_tender_details(t["id"])

            # только один лот
            lots = tender.get("lots", [])
            if len(lots) != 1:
                continue

            lot_id = lots[0]["id"]

            # только один предмет закупки
            items = [i for i in tender.get("items", []) if i.get("relatedLot") == lot_id]
            if len(items) != 1:
                continue

            item = items[0]

            # фильтр по CPV
            if not item["classification"]["id"].startswith(cpv_code):
                continue

            # победитель
            awards = tender.get("awards", [])
            award = next((a for a in awards if a["status"] == "active"), None)
            if not award:
                continue

            qty = item.get("quantity")
            if not qty or qty == 0:
                continue

            amount = award["value"]["amount"]
            price = amount / qty

            results.append({
                "tender_id": tender["id"],
                "description": item.get("description"),
                "quantity": qty,
                "amount": amount,
                "price": price,
                "date": tender["dateModified"]
            })

            if len(results) >= limit:
                return results

        offset = page["next_page"]["offset"]
