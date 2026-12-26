import csv


def read_csv_file(filename):
    data = []
    with open(filename, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f) #-> словарь
        for row in reader:
            try:
            # переводим числовые столбцы из строк в целые числа
                row["id"] = int(row["id"])
                row["year"] = int(row["year"])
                row["month"] = int(row["month"])
                row["aboard"] = int(row["aboard"])
                row["fatalities"] = int(row["fatalities"])
            except (ValueError, KeyError):
                continue
            
            data.append(row)
    return data
