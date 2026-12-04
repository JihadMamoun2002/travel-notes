"""Small travel journal practice project, developed with AI assistance."""
import argparse
import json
from pathlib import Path


def search_notes(entries, keyword):
    keyword = keyword.casefold()
    return [entry for entry in entries if keyword in (entry['destination'] + ' ' + entry['note']).casefold()]


def main():
    parser = argparse.ArgumentParser(description='Search sample travel notes')
    parser.add_argument('keyword', nargs='?', default='')
    args = parser.parse_args()
    entries = json.loads(Path(__file__).with_name('notes.json').read_text(encoding='utf-8'))
    for entry in search_notes(entries, args.keyword):
        print(f"{entry['destination']}: {entry['note']}")


if __name__ == '__main__':
    main()
