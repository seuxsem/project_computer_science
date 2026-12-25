import csv


def read_csv_file(filename):
    data = []
    f = open(filename, mode="r", encoding="utf-8")
    reader = csv.DictReader(f)
    for row in reader:
        # переводим числовые столбцы из строк в целые числа
        row["id"] = int(row["id"])
        row["year"] = int(row["year"])
        row["month"] = int(row["month"])
        row["aboard"] = int(row["aboard"])
        row["fatalities"] = int(row["fatalities"])
        data.append(row)
    f.close()
    return data
