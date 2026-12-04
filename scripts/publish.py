"""Add the latest portfolio fingerprint to fingerprints.csv and write a file to timestamp.

Reads the website's public address, which returns only the latest saved day and its fingerprint. Adds a line only
when that (date, fingerprint) pair is new. Prints the stamp file to timestamp, or nothing when nothing changed.
"""
import csv, datetime, json, os, re, sys, urllib.request

URL = os.environ.get('FINGERPRINT_URL', 'https://giuseppe-research-data.giuseppegiobbe.workers.dev/v1/public/portfolio-fingerprint.json')
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(HERE, 'fingerprints.csv')


def latest():
    req = urllib.request.Request(URL, headers={'User-Agent': 'portfolio-record-publisher'})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.loads(r.read(4096))
    day, sha = body.get('data_through'), body.get('sha256')
    if body.get('schema') != 'portfolio-fingerprint-v1' or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', day or '') or not re.fullmatch(r'[0-9a-f]{64}', sha or ''):
        sys.exit('Unexpected response from ' + URL)
    return day, sha


def main():
    day, sha = latest()
    with open(CSV, newline='') as f:
        rows = list(csv.DictReader(f))
    if any(r['data_through'] == day and r['sha256'] == sha for r in rows):
        print('', end='')
        return
    if rows and day < max(r['data_through'] for r in rows):
        sys.exit(f'Refusing to add {day}: older than the latest published day')
    note = 'correction' if any(r['data_through'] == day for r in rows) else ''
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    with open(CSV, 'a', newline='') as f:
        csv.writer(f, lineterminator='\n').writerow([day, sha, now, note])
    stamp = os.path.join(HERE, 'stamps', f'{day}{"-correction-" + now[:10] if note else ""}.txt')
    with open(stamp, 'w') as f:
        f.write(f"Giuseppe's portfolio record\ndata_through: {day}\nsha256: {sha}\npublished_at: {now}\n")
    print(os.path.relpath(stamp, HERE))


if __name__ == '__main__':
    main()
