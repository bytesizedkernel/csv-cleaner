import csv
with open("shopping.csv", "r") as f:
    reader = csv.reader(f)
    rows = list(reader)

cleaned = []
for row in rows:
    clean_row = [cell.strip() for cell in row]
    if any(clean_row):
        cleaned.append(clean_row)

with open("clean_shopping.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(cleaned)

print("Cleaned rows:")
for row in cleaned:
    print(row)
