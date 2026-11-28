import csv
import gspread

# connect to Google using your key file
gc = gspread.service_account(filename="creds.json")

# open your sheet (name must match exactly)
sheet = gc.open("prices").sheet1

# read the csv you made earlier
with open("prices.csv", encoding="utf-8") as f:
    data = list(csv.reader(f))

# numbers come out as text from csv, so turn prices back into numbers
for row in data[1:]:
    row[1] = float(row[1])

sheet.clear()
sheet.update(range_name="A1", values=data)

print(f"Sent {len(data) - 1} rows to the sheet")