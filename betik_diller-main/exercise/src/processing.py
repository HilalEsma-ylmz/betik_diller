from .dekorator import required_columns

@required_columns({"name","age","city"})
def clean_records(rows: list[dict]) -> list[dict]:
    cleaned: list[dict] = []
    for r in rows:
        name = (r.get("name") or "").strip()
        age_raw = (r.get("age") or "").strip()
        city = (r.get("city") or "").strip()
        if not age_raw.isdigit():
            continue
        age = int(age_raw)
        cleaned.append({"name": name, "age": age, "city": city})
    return cleaned

def stats (rows: list[dict]) -> dict:
    if not rows:
        return {"count": 0, "avg_age": 0, "by_city": {}}
    ages = [r["age"] for r in rows]
    by_city: dict[str, int] = {}
    for r in rows:
        city = r["city"]
        by_city[city] = by_city.get(city, 0) + 1
    return {"count": len(rows), "avg_age": sum(ages)/len(ages), "by_city": by_city}

def build_report(st:dict)->str:
    lines: list[str] = []
    lines.append("Rapor")
    lines.append("")
    lines.append(f"Geçerli kayıt sayısı: {st['count']}")
    lines.append(f"Ortalama yaş: {st['avg_age']:.2f}")
    lines.append("Şehir dağılımı:")
    for c,n in sorted(st["by_city"].items()):
        lines.append(f"- {c}: {n}")
    return  "\n".join(lines) +"\n"
