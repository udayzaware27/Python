import csv

cleaned = []
with open("sample_data_10_rows.csv", "r") as f:
    reader =csv.DictReader(f)
    for row in reader:
        row["Name"] = row["Name"].strip().title()
        cleaned.append(row)

with open("cleaned_data.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames = reader.fieldnames)
    writer.writeheader()
    writer.writerows(cleaned)
    print("cleaned_data.csv is created....")
