from stats import get_cpv_stats


def main():
    cpv = input("Введите код CPV (например 03110000-5): ").strip()
    months = int(input("Введите количество месяцев (1-3): ").strip())

    print(f"\nСбор статистики по CPV {cpv} за {months} мес...\n")

    stats = get_cpv_stats(cpv, months)

    for s in stats:
        print(
            s["tender_id"],
            "|", s["description"],
            "| qty:", s["quantity"],
            "| amount:", s["amount"],
            "| price:", round(s["price"], 2),
            "|", s["date"]
        )

    print(f"\nГотово. Найдено записей: {len(stats)}")


if __name__ == "__main__":
    main()
