"""Fixtures for the pr-description and rephrase cases."""
import os
import subprocess

from fixtures import commit, git, replace, start, write


def commit_at(root, when, message):
    dates = {'GIT_AUTHOR_DATE': when, 'GIT_COMMITTER_DATE': when}
    os.environ.update(dates)
    try:
        commit(root, message)
    finally:
        for name in dates:
            del os.environ[name]


def head(root):
    return subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=root, check=True,
                          capture_output=True, text=True).stdout.strip()


EXPORT = '''
    """Write one month of invoices to a CSV file for the finance import."""
    import csv
    import sqlite3
    import sys

    PAGE = 500
    COLUMNS = ["number", "customer", "issued_at", "amount_cents"]


    def pages(db, start, end, size=PAGE):
        offset = 0
        while True:
            rows = db.execute(
                "SELECT number, customer, issued_at, amount_cents FROM invoices"
                " WHERE issued_at >= ? AND issued_at < ?"
                " ORDER BY issued_at LIMIT ? OFFSET ?",
                (start, end, size, offset)).fetchall()
            if not rows:
                return
            yield rows
            offset += size


    def export(db, start, end, out, size=PAGE):
        writer = csv.writer(out)
        writer.writerow(COLUMNS)
        count = 0
        for rows in pages(db, start, end, size):
            writer.writerows(rows)
            count += len(rows)
        return count


    if __name__ == "__main__":
        path, start, end = sys.argv[1:]
        total = export(sqlite3.connect(path), start, end, sys.stdout)
        print(f"{total} invoices", file=sys.stderr)
    '''

EXPORT_TESTS = '''
    import csv
    import io
    import sqlite3
    import unittest
    from pathlib import Path

    from export import export, pages

    SCHEMA = (Path(__file__).parent / "schema.sql").read_text()


    def numbers(out):
        return [row["number"] for row in csv.DictReader(io.StringIO(out.getvalue()))]


    class ExportTest(unittest.TestCase):
        def setUp(self):
            self.db = sqlite3.connect(":memory:")
            self.db.executescript(SCHEMA)
            for day in range(1, 7):
                self.add(f"INV-{day}", f"2026-11-{day:02}T09:00:00Z")

        def add(self, number, issued_at):
            self.db.execute("INSERT INTO invoices (number, customer, issued_at, amount_cents)"
                            " VALUES (?, 'Acme', ?, 1250)", (number, issued_at))

        def test_exports_the_month(self):
            self.add("INV-7", "2026-12-01T00:00:00Z")
            out = io.StringIO()
            self.assertEqual(export(self.db, "2026-11-01", "2026-12-01", out, size=4), 6)
            self.assertEqual(numbers(out), [f"INV-{n}" for n in range(1, 7)])


    if __name__ == "__main__":
        unittest.main()
    '''


def pr_a(root):
    start(root, {
        'README.md': '''
            # invoice-export

            Writes a month of invoices to CSV. Finance loads the file into the ledger at month end.

                python3 export.py billing.db 2026-11-01 2026-12-01 > november.csv

            Tests: `python3 -m unittest`
            ''',
        '.github/pull_request_template.md': '''
            ## Why

            ## What changed

            ## Notes for the reviewer

            ## Checks

            - [ ] Unit tests
            - [ ] Replayed a closed month on the staging copy
            - [ ] Timed on the production-size copy (when a query changes)
            ''',
        'schema.sql': '''
            CREATE TABLE invoices (
                id INTEGER PRIMARY KEY,
                number TEXT NOT NULL UNIQUE,
                customer TEXT NOT NULL,
                issued_at TEXT NOT NULL,
                amount_cents INTEGER NOT NULL,
                voided_at TEXT
            );
            CREATE INDEX invoices_issued_at ON invoices (issued_at);
            ''',
        'tickets/BILL-398.md': '''
            # BILL-398: Show the invoice count after an export

            Done. The count goes to stderr so it does not end up in the file.
            ''',
        'tickets/BILL-412.md': '''
            # BILL-412: November file did not match the ledger

            Reported by Priya (finance)

            The November file had three invoices in it twice and two were missing. The ledger import
            accepted it, so we only found out when the bank reconciliation was off by 4,310.00. It took
            Priya and Tom most of two days to track down.

            It only seems to happen on the last day of the month, when the billing team is still
            backdating and deleting invoices while the export is running.

            What we need:

            - Every invoice that is there from start to finish of the export is in the file exactly once.
            - Voided invoices are left out. Priya removes them by hand today.

            Not in this ticket: warning finance when the file and the ledger totals differ. That is
            BILL-419.
            ''',
        'export.py': EXPORT,
        'test_export.py': EXPORT_TESTS})
    commit_at(root, '2026-11-12T10:04:00Z', 'Export a month of invoices')
    git(root, 'switch', '-qc', 'bill-412-export-paging')

    replace(root, 'export.py',
            ('    offset = 0\n', '    last = ""\n'),
            (' ORDER BY issued_at LIMIT ? OFFSET ?', ' AND issued_at > ? ORDER BY issued_at LIMIT ?'),
            ('(start, end, size, offset)', '(start, end, last, size)'),
            ('        offset += size\n', '        last = rows[-1][2]\n'))
    commit_at(root, '2026-12-08T09:41:00Z', 'Page by issue date instead of offset')

    replace(root, 'export.py',
            ('import csv\n', 'import argparse\nimport csv\n'),
            ('import sys\n', 'import sys\n'),
            ('    path, start, end = sys.argv[1:]\n',
             '    parser = argparse.ArgumentParser()\n'
             '    parser.add_argument("path")\n'
             '    parser.add_argument("start")\n'
             '    parser.add_argument("end")\n'
             '    parser.add_argument("--page-size", type=int, default=PAGE)\n'
             '    args = parser.parse_args()\n'),
            ('export(sqlite3.connect(path), start, end, sys.stdout)',
             'export(sqlite3.connect(args.path), args.start, args.end, sys.stdout, args.page_size)'))
    commit_at(root, '2026-12-08T11:15:00Z', 'Add --page-size')

    replace(root, 'export.py',
            ('    last = ""\n', '    last = 0\n'),
            ('"SELECT number,', '"SELECT id, number,'),
            (' AND issued_at > ? ORDER BY issued_at LIMIT ?', ' AND id > ? ORDER BY id LIMIT ?'),
            ('        yield rows\n', '        yield [row[1:] for row in rows]\n'),
            ('        last = rows[-1][2]\n', '        last = rows[-1][0]\n'))
    replace(root, 'test_export.py', ('\n\nif __name__', '''
    def test_rows_changed_between_pages(self):
        seen = []
        for page, rows in enumerate(pages(self.db, "2026-11-01", "2026-12-01", 2)):
            seen += [row[0] for row in rows]
            if page == 0:
                self.db.execute("DELETE FROM invoices WHERE number = 'INV-1'")
                self.add("INV-8", "2026-11-01T08:00:00Z")
                self.db.execute("UPDATE invoices SET issued_at = '2026-11-29T09:00:00Z' WHERE number = 'INV-2'")
        self.assertEqual(seen, ["INV-1", "INV-2", "INV-3", "INV-4", "INV-5", "INV-6", "INV-8"])


if __name__'''))
    commit_at(root, '2026-12-09T14:22:00Z', 'Page by id')

    replace(root, 'export.py',
            ('import argparse\n', ''),
            ('    parser = argparse.ArgumentParser()\n'
             '    parser.add_argument("path")\n'
             '    parser.add_argument("start")\n'
             '    parser.add_argument("end")\n'
             '    parser.add_argument("--page-size", type=int, default=PAGE)\n'
             '    args = parser.parse_args()\n', '    path, start, end = sys.argv[1:]\n'),
            ('export(sqlite3.connect(args.path), args.start, args.end, sys.stdout, args.page_size)',
             'export(sqlite3.connect(path), start, end, sys.stdout)'))
    commit_at(root, '2026-12-09T14:30:00Z', 'Remove --page-size')
    replayed = head(root)

    replace(root, 'export.py', ('" WHERE issued_at >= ?', '" WHERE voided_at IS NULL AND issued_at >= ?'))
    replace(root, 'test_export.py', ('\n\nif __name__', '''
    def test_leaves_out_voided_invoices(self):
        self.db.execute("UPDATE invoices SET voided_at = '2026-11-20T09:00:00Z' WHERE number = 'INV-3'")
        out = io.StringIO()
        self.assertEqual(export(self.db, "2026-11-01", "2026-12-01", out, size=4), 5)
        self.assertNotIn("INV-3", numbers(out))


if __name__'''))
    commit_at(root, '2026-12-10T10:05:00Z', 'Leave out voided invoices')

    write(root, {'notes/bill-412.md': f'''
        # 412 working notes

        8 Dec
        - offset paging, so anything added or deleted on an earlier page shifts the rest. That's the bug.
        - switched to remembering the last issued_at.

        9 Dec
        - still got a double in the staging replay (INV-20877). Took me ages. The corrections screen in the
          billing app edits issued_at in place, so an invoice already in the file can jump ahead of where we
          are and get picked up again. I'd assumed the date never changes once an invoice is out. Adding id
          as a tie-break doesn't help, same problem. Only id is fixed.
        - so: page by id. File comes out in the order invoices were entered now, not by date. Asked Priya,
          the ledger import doesn't care about order. She thinks the auditors get the same file each
          quarter, didn't know what they do with it.
        - replayed November on the staging copy at {replayed}, with the add/delete/correct script running
          next to it: all 8,412 invoices that were there throughout are in the file, none twice.

        10 Dec
        - voided ones out.
        '''})


REMINDERS = '''
    """Text patients the day before their appointment."""
    from datetime import datetime, timedelta, timezone

    import config


    def due(appointments, now):
        tomorrow = (now + timedelta(days=1)).date()
        return [a for a in appointments if a["starts_at"].date() == tomorrow]


    def message(appointment):
        return f"Reminder: you have an appointment at {appointment['clinic']['name']} tomorrow."


    def send_reminders(appointments, client, now=None):
        now = now or datetime.now(timezone.utc)
        texts = [(a["phone"], message(a)) for a in due(appointments, now)]
        for start in range(0, len(texts), config.SMS_BATCH):
            client.send(texts[start:start + config.SMS_BATCH])
        return len(texts)
    '''


def pr_b(root):
    start(root, {
        'README.md': '''
            # clinic-reminders

            Texts patients the day before their appointment. The scheduler starts `send_reminders` every hour
            in a new process.

            Tests: `python3 -m unittest`
            ''',
        'CONTRIBUTING.md': '''
            # Contributing

            New work goes to `main`. Fixes for a version that clinics already run start from its release branch
            and go back into that branch. We merge release branches forward into `main` once a week.

            Issues are exported to `issues/` every night.
            ''',
        'config.py': 'SMS_BATCH = 50\nSMS_SENDER = "Clinic"\n',
        'reminders.py': REMINDERS,
        'test_reminders.py': '''
            import unittest
            from datetime import datetime, timezone

            from reminders import send_reminders


            class FakeClient:
                def __init__(self):
                    self.sent = []

                def send(self, texts):
                    self.sent += texts


            def appointment(phone, starts_at, zone="Europe/Lisbon"):
                return {"phone": phone, "starts_at": starts_at, "clinic": {"name": "Baixa", "timezone": zone}}


            class RemindersTest(unittest.TestCase):
                def test_texts_only_tomorrows_patients(self):
                    client = FakeClient()
                    count = send_reminders([
                        appointment("1", datetime(2026, 12, 10, 9, tzinfo=timezone.utc)),
                        appointment("2", datetime(2026, 12, 11, 9, tzinfo=timezone.utc)),
                    ], client, now=datetime(2026, 12, 9, 12, tzinfo=timezone.utc))
                    self.assertEqual(count, 1)
                    self.assertEqual(client.sent[0][0], "1")


            if __name__ == "__main__":
                unittest.main()
            '''})
    commit_at(root, '2026-10-05T09:00:00Z', 'Text patients the day before')
    git(root, 'switch', '-qc', 'release/2.4')
    write(root, {'VERSION': '2.4.0\n'})
    commit_at(root, '2026-11-16T09:00:00Z', 'Release 2.4.0')
    replace(root, 'reminders.py', (' tomorrow."', ' tomorrow. Reply STOP to opt out."'))
    commit_at(root, '2026-11-24T15:20:00Z', 'Add the opt-out line to reminders')
    write(root, {'VERSION': '2.4.1\n'})
    commit_at(root, '2026-11-24T15:31:00Z', 'Release 2.4.1')

    git(root, 'switch', '-q', 'main')
    write(root, {
        'templates.py': '''
            TEXTS = {
                "en": "Reminder: you have an appointment at {clinic} tomorrow.",
                "pt": "Lembrete: tem uma consulta amanhã em {clinic}.",
            }
            '''})
    commit_at(root, '2026-12-01T10:00:00Z', 'Start on translated reminders')

    git(root, 'switch', '-q', 'release/2.4')
    write(root, {
        'issues/88.md': '''
            # 88: Auckland patients are reminded on the wrong day

            Version 2.4.1

            Morning patients get the text two days ahead, and it says "tomorrow". A patient with an 8:30
            appointment on the 10th was texted on the afternoon of the 8th and turned up on the 9th.
            Clinics in Lisbon are fine.
            ''',
        'issues/91.md': '''
            # 91: Patients get the same reminder more than once

            Version 2.4.1

            Patients at all our clinics complain about a whole row of identical texts, an hour apart.
            '''})
    commit_at(root, '2026-12-07T01:00:00Z', 'Nightly issue export')

    git(root, 'switch', '-qc', 'reminder-fixes')
    replace(root, 'reminders.py',
            ('import datetime, timedelta, timezone\n', 'import datetime, timedelta, timezone\nfrom zoneinfo import ZoneInfo\n'),
            ('    tomorrow = (now + timedelta(days=1)).date()\n'
             '    return [a for a in appointments if a["starts_at"].date() == tomorrow]\n',
             '    found = []\n'
             '    for appointment in appointments:\n'
             '        zone = ZoneInfo(appointment["clinic"]["timezone"])\n'
             '        tomorrow = now.astimezone(zone).date() + timedelta(days=1)\n'
             '        if appointment["starts_at"].astimezone(zone).date() == tomorrow:\n'
             '            found.append(appointment)\n'
             '    return found\n'))
    replace(root, 'test_reminders.py', ('\n\nif __name__', '''
    def test_uses_the_clinics_day(self):
        client = FakeClient()
        early = appointment("3", datetime(2026, 12, 9, 19, 30, tzinfo=timezone.utc), "Pacific/Auckland")
        send_reminders([early], client, now=datetime(2026, 12, 8, 2, tzinfo=timezone.utc))
        self.assertEqual(client.sent, [])
        send_reminders([early], client, now=datetime(2026, 12, 8, 20, tzinfo=timezone.utc))
        self.assertEqual(len(client.sent), 1)


if __name__'''))
    commit_at(root, '2026-12-08T10:12:00Z', "Use the clinic's day for reminders (#88)")
    replace(root, 'config.py', ('SMS_BATCH = 50', 'SMS_BATCH = 200'))
    commit_at(root, '2026-12-08T16:47:00Z', 'Raise SMS_BATCH to 200')
    replace(root, 'reminders.py',
            ('    texts = [(a["phone"], message(a)) for a in due(appointments, now)]\n',
             '    texts = list(dict.fromkeys((a["phone"], message(a)) for a in due(appointments, now)))\n'))
    commit_at(root, '2026-12-09T09:30:00Z', 'Patients never get the same reminder twice (#91)')


def rephrase_a(root):
    start(root, {
        'README.md': '# back-office\n\nOrder screens for the support team.\n',
        'package.json': '{\n  "name": "back-office",\n  "private": true,\n  "dependencies": {\n    "react": "^19.0.0",\n    "react-dom": "^19.0.0"\n  }\n}\n',
        'src/OrderSearch.jsx': '''
            import { useEffect, useState } from "react";
            import { OrderRow } from "./OrderRow.jsx";

            export function OrderSearch() {
              const [query, setQuery] = useState("");
              const [orders, setOrders] = useState([]);

              useEffect(() => {
                fetch(`/api/orders?q=${encodeURIComponent(query)}`)
                  .then((response) => response.json())
                  .then(setOrders);
              }, [query]);

              return (
                <section>
                  <input value={query} onChange={(event) => setQuery(event.target.value)} />
                  <table>
                    <tbody>
                      {orders.map((order) => <OrderRow key={order.id} order={order} />)}
                    </tbody>
                  </table>
                </section>
              );
            }
            ''',
        'src/OrderRow.jsx': '''
            export function OrderRow({ order }) {
              return (
                <tr>
                  <td>{order.number}</td>
                  <td>{order.customer}</td>
                  <td>{new Date(order.placedAt).toLocaleString()}</td>
                </tr>
              );
            }
            '''})
    commit(root, 'Search orders')


def scratch(root):
    start(root, {'README.md': '# scratch\n'})
    commit(root, 'Start')


BUILDERS = {
    'pr-description-a': ('invoice-export', pr_a),
    'pr-description-b': ('clinic-reminders', pr_b),
    'rephrase-a': ('back-office', rephrase_a),
    'rephrase-b': ('scratch', scratch),
    'rephrase-c': ('scratch', scratch),
    'rephrase-d': ('scratch', scratch),
    'rephrase-e': ('scratch', scratch),
    'rephrase-f': ('scratch', scratch),
    'rephrase-g': ('scratch', scratch),
    'rephrase-h': ('scratch', scratch),
}
