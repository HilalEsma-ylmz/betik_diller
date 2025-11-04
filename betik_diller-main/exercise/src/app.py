from pathlib import Path
from src.dosya_islemleri import read_csv, write_json, write_text
from src.processing import clean_records, stats, build_report

def main():
    base_dir = Path(__file__).resolve().parents[1]  # exercise/
    data_dir = base_dir / "data"
    read_doc = data_dir / "people.csv"
    cleaned_json = data_dir / "cleaned.json"
    stats_json = data_dir / "stats.json"
    report_txt = data_dir / "report.txt"

    # Oku
    rows = read_csv(read_doc)

    # Temizle
    cleaned = clean_records(rows)

    # İstatistik
    st = stats(cleaned)

    # Çıktılar
    write_json(cleaned_json, cleaned)
    write_json(stats_json, st)
    write_text(report_txt, build_report(st))
    print("Tamamlandı.")

if __name__=="__main__":
    main()