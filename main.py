import csv
import sys

def read_csv(path):
    with open(path) as f:
        return list(csv.DictReader(f))

def filter_rows(rows, col, val):
    return [r for r in rows if r.get(col) == val]

def print_table(rows):
    if not rows:
        print("No data.")
        return
    headers = list(rows[0].keys())
    print(",".join(headers))
    for r in rows:
        print(",".join(str(r[h]) for h in headers))

if __name__ == "__main__":
    data = read_csv(sys.argv[1])
    if len(sys.argv) == 4:
        data = filter_rows(data, sys.argv[2], sys.argv[3])
    print_table(data)

def write_csv(rows, path):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

def sort_by(rows, col, reverse=False):
    return sorted(rows, key=lambda r: r.get(col, ""), reverse=reverse)
