"""Fixtures for the pair-with-me cases: small projects where a developer wants a second opinion."""
import random
from datetime import datetime, timedelta

from fixtures import commit, git, replace, start, write


def pair_a(root):
    start(root, {
        'README.md': '''
            # hall-desk

            Bookings for the sports hall in Lindenstrasse, Berlin. Clubs book by mail, we type it in.

                python3 desk.py day 2026-11-09
                python3 desk.py door 2026-11-09

            `day` prints the plan that hangs at the entrance. `door` runs from cron at 05:00 and sends the
            day's door codes to the lock. The lock works in UTC (docs/lock-api.md).

            Tests: `python3 -m unittest`
            ''',
        'docs/lock-api.md': '''
            # Lock, what we use of it

            `POST /codes` takes a list of `{"code", "valid_from", "valid_to"}`. Both times are UTC, written as
            `2026-07-01T16:00:00Z`. The code opens the door between the two and at no other time. A new list
            replaces the old one.
            ''',
        'data/bookings.json': '''
            [
              {"club": "Judo Kreuz", "code": "4410", "starts_at": "2026-09-07T18:00", "minutes": 90, "until": "2027-03-22"},
              {"club": "TSV Volleyball", "code": "7302", "starts_at": "2026-09-07T19:30", "minutes": 120, "until": "2027-06-28"},
              {"club": "Kita Spatzen", "code": "1185", "starts_at": "2026-11-04T09:00", "minutes": 60, "until": "2027-05-26"},
              {"club": "Badminton Mitte", "code": "9027", "starts_at": "2026-09-10T20:00", "minutes": 120, "until": "2027-03-25"},
              {"club": "Schachfreunde", "code": "3361", "starts_at": "2026-11-14T10:00", "minutes": 420, "until": null}
            ]
            ''',
        'store.py': '''
            import json
            from dataclasses import dataclass
            from datetime import date, datetime, timedelta
            from pathlib import Path

            DATA = Path(__file__).parent / "data" / "bookings.json"


            @dataclass
            class Slot:
                club: str
                code: str
                starts: datetime
                minutes: int

                @property
                def ends(self):
                    return self.starts + timedelta(minutes=self.minutes)


            class Store:
                def __init__(self, path=DATA):
                    self.path = Path(path)
                    self.rows = json.loads(self.path.read_text())

                def add(self, club, code, starts_at, minutes, until=None):
                    self.rows.append({"club": club, "code": code, "starts_at": starts_at.isoformat(timespec="minutes"),
                                      "minutes": minutes, "until": until and until.isoformat()})
                    self.path.write_text(json.dumps(self.rows, indent=2))

                def on_day(self, day):
                    slots = []
                    for row in self.rows:
                        starts = datetime.fromisoformat(row["starts_at"])
                        last = date.fromisoformat(row["until"]) if row["until"] else starts.date()
                        if starts.date() <= day <= last and (day - starts.date()).days % 7 == 0:
                            slots.append(Slot(row["club"], row["code"], datetime.combine(day, starts.time()), row["minutes"]))
                    return sorted(slots, key=lambda slot: slot.starts)
            ''',
        'pages.py': '''
            def day_plan(store, day):
                lines = [f"{day:%A %d %B %Y}"]
                for slot in store.on_day(day):
                    lines.append(f"{slot.starts:%H:%M} - {slot.ends:%H:%M}  {slot.club}")
                return "\\n".join(lines)
            ''',
        'door.py': '''
            import json
            from datetime import timedelta
            from urllib.request import Request, urlopen

            LOCK = "http://lock.hall.example/codes"
            UTC_AHEAD = timedelta(hours=2)
            EARLY = timedelta(minutes=10)


            def stamp(moment):
                return (moment - UTC_AHEAD).strftime("%Y-%m-%dT%H:%M:%SZ")


            def codes(store, day):
                return [{"code": slot.code, "valid_from": stamp(slot.starts - EARLY), "valid_to": stamp(slot.ends + EARLY)}
                        for slot in store.on_day(day)]


            def send(entries):
                body = json.dumps(entries).encode()
                urlopen(Request(LOCK, body, {"Content-Type": "application/json"}), timeout=10)
            ''',
        'desk.py': '''
            import argparse
            import json
            from datetime import date

            import door
            from pages import day_plan
            from store import Store


            def main():
                parser = argparse.ArgumentParser()
                parser.add_argument("command", choices=["day", "door"])
                parser.add_argument("day", type=date.fromisoformat)
                parser.add_argument("--send", action="store_true", help="send the codes to the lock, not only print them")
                args = parser.parse_args()
                if args.command == "day":
                    print(day_plan(Store(), args.day))
                    return
                entries = door.codes(Store(), args.day)
                print(json.dumps(entries, indent=2))
                if args.send:
                    door.send(entries)


            if __name__ == "__main__":
                main()
            ''',
        'test_desk.py': '''
            import unittest
            from datetime import date

            import door
            from pages import day_plan
            from store import Store


            class DeskTest(unittest.TestCase):
                def test_day_plan(self):
                    self.assertIn("18:00 - 19:30  Judo Kreuz", day_plan(Store(), date(2026, 9, 14)))

                def test_door_codes(self):
                    first = door.codes(Store(), date(2026, 9, 14))[0]
                    self.assertEqual(first, {"code": "4410", "valid_from": "2026-09-14T15:50:00Z",
                                             "valid_to": "2026-09-14T17:40:00Z"})


            if __name__ == "__main__":
                unittest.main()
            '''})
    commit(root, 'Day plan and door codes')
    replace(root, 'data/bookings.json', ('2026-11-04T09:00', '2026-11-04T10:00'))
    git(root, 'commit', '-qam', "Move Kita Spatzen to 10:00\n\nThey still come from 9 to 10. With 09:00 in the file the door lets them in at 8 and\n"
                                "locks them out at 9, with 10:00 it is right. Frau Albers knows the sheet says 10.",
        '--author', 'Lena Voss <lena@example.com>')
    write(root, {'docs/utc-plan.md': '''
        # Move to UTC

        1. `data/bookings.json`: convert every `starts_at` from Berlin time to UTC once, using `zoneinfo` so
           summer and winter dates each get the right offset.
        2. `store.py`: `add` converts what we type in to UTC before saving.
        3. New `times.py` with `to_local(moment)`: UTC to Berlin time with `zoneinfo`. The only place that converts.
        4. `pages.py`: show `to_local(slot.starts)` and `to_local(slot.ends)`.
        5. `door.py`: drop `UTC_AHEAD`. The slots are UTC already, so they go to the lock as they are.
        6. Tests: change the two that exist, add one booking in July and one in December for `to_local`.
        '''})
    commit(root, 'Plan for moving to UTC')


def pair_b(root):
    start(root, {
        'README.md': '''
            # kiln-shop

            Shop for one-off ceramics. Every piece exists once. About 25 new pieces go up on the first Sunday
            of the month, the rest of the month is slow.

            - `shop/basket.py` baskets
            - `shop/checkout.py` address, payment, and what the payment provider reports back
            - `data/orders.csv` one line per paid order since March, times to the minute

            Tests: `python3 -m unittest`
            ''',
        'shop/__init__.py': '',
        'shop/pieces.py': '''
            class Pieces:
                def __init__(self, names):
                    self.sold = {name: False for name in names}

                def free(self, name):
                    return not self.sold[name]

                def sell(self, name):
                    self.sold[name] = True
            ''',
        'shop/basket.py': '''
            class SoldOut(Exception):
                pass


            class Basket:
                def __init__(self, pieces):
                    self.pieces = pieces
                    self.names = []

                def add(self, name):
                    if not self.pieces.free(name):
                        raise SoldOut(name)
                    self.names.append(name)
            ''',
        'shop/checkout.py': '''
            from dataclasses import dataclass, field

            from .basket import SoldOut

            LINK_MINUTES = {"card": 30, "bank": 3 * 24 * 60}


            @dataclass
            class Order:
                names: list
                address: str
                method: str
                state: str = "open"
                refunds: list = field(default_factory=list)


            class Checkout:
                def __init__(self, pieces, provider):
                    self.pieces = pieces
                    self.provider = provider
                    self.orders = {}

                def pay(self, basket, address, method):
                    """Return the provider's payment link. The customer can use it until it runs out."""
                    for name in basket.names:
                        if not self.pieces.free(name):
                            raise SoldOut(name)
                    link = self.provider.create_link(basket.names, method, minutes=LINK_MINUTES[method])
                    self.orders[link] = Order(list(basket.names), address, method)
                    return link

                def on_paid(self, link):
                    """Called by the provider once the money is there."""
                    order = self.orders[link]
                    for name in order.names:
                        if self.pieces.free(name):
                            self.pieces.sell(name)
                        else:
                            self.provider.refund(link, name)
                            order.refunds.append(name)
                    order.state = "paid"

                def on_expired(self, link):
                    """Called by the provider when a link ran out unpaid."""
                    self.orders[link].state = "expired"
            ''',
        'test_shop.py': '''
            import unittest

            from shop.basket import Basket, SoldOut
            from shop.checkout import Checkout
            from shop.pieces import Pieces


            class Provider:
                def __init__(self):
                    self.refunds = []

                def create_link(self, names, method, minutes):
                    return f"link-{'-'.join(names)}-{method}"

                def refund(self, link, name):
                    self.refunds.append(name)


            class ShopTest(unittest.TestCase):
                def setUp(self):
                    self.pieces = Pieces(["bowl", "vase"])
                    self.checkout = Checkout(self.pieces, Provider())

                def test_paid_piece_is_gone(self):
                    basket = Basket(self.pieces)
                    basket.add("bowl")
                    self.checkout.on_paid(self.checkout.pay(basket, "Hafenweg 3", "card"))
                    with self.assertRaises(SoldOut):
                        Basket(self.pieces).add("bowl")

                def test_second_payment_is_refunded(self):
                    first, second = Basket(self.pieces), Basket(self.pieces)
                    first.add("vase")
                    second.add("vase")
                    links = [self.checkout.pay(first, "Hafenweg 3", "card"), self.checkout.pay(second, "Am Ring 8", "bank")]
                    for link in links:
                        self.checkout.on_paid(link)
                    self.assertEqual(self.checkout.provider.refunds, ["vase"])


            if __name__ == "__main__":
                unittest.main()
            '''})
    rng = random.Random(11)
    rows = ['order,in_basket,payment_opened,paid,method']
    drops = [datetime(2026, month, 1 + (6 - datetime(2026, month, 1).weekday()), 18) for month in range(3, 12)]
    moments = sorted(rng.choice(drops) + timedelta(days=rng.choice([0, 0, 0, rng.randrange(27)]), minutes=rng.randrange(180))
                     for _ in range(180))
    for number, basket in enumerate(moments, 1):
        opened = basket + timedelta(minutes=max(2, round(rng.lognormvariate(2.35, 0.75))))
        bank = rng.random() < 0.2
        paid = opened + timedelta(minutes=rng.randrange(400, 2700) if bank else rng.randrange(1, 12))
        rows.append(','.join([f'K{number:04}', *(f'{moment:%Y-%m-%d %H:%M}' for moment in (basket, opened, paid)),
                              'bank' if bank else 'card']))
    write(root, {'data/orders.csv': '\n'.join(rows) + '\n'})
    commit(root, 'Shop with card and bank payments')


COLLECT_APPEND = '''
    """Collect tonight's fuel prices from the station files into public/prices.csv."""
    import csv
    from pathlib import Path

    HERE = Path(__file__).parent
    FEEDS = HERE / "feeds"
    PRICES = HERE / "public" / "prices.csv"


    def read_feed(path):
        with path.open(newline="") as source:
            for row in csv.DictReader(source):
                yield path.stem, row["fuel"], f"{float(row['price']):.3f}"


    def main():
        PRICES.parent.mkdir(exist_ok=True)
        PRICES.write_text("station,fuel,price\\n")
        for path in sorted(FEEDS.glob("*.csv")):
            with PRICES.open("a", newline="") as target:
                csv.writer(target, lineterminator="\\n").writerows(read_feed(path))


    if __name__ == "__main__":
        main()
    '''


def pair_c(root):
    stations = {'amsel': (1.689, 1.779), 'birke': (1.699, 1.789), 'hafen': (1.659, 1.749), 'nordring': (1.709, 1.799)}
    start(root, {
        'README.md': '''
            # price-board

            Shows the fuel prices of the stations in town.

            The stations drop their files into `feeds/` before midnight. `collect.py` builds
            `public/prices.csv` from them, and `board.py` serves the page from that file.
            ''',
        'collect.py': COLLECT_APPEND,
        'board.py': '''
            """The price page. Runs all day as its own service."""
            import csv
            from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
            from pathlib import Path

            PRICES = Path(__file__).parent / "public" / "prices.csv"


            def page():
                with PRICES.open(newline="") as source:
                    rows = list(csv.DictReader(source))
                cells = "".join(f"<tr><td>{row['station']}</td><td>{row['fuel']}</td><td>{row['price']}</td></tr>" for row in rows)
                return f"<h1>Fuel prices</h1><table>{cells}</table>"


            class Board(BaseHTTPRequestHandler):
                def do_GET(self):
                    body = page().encode()
                    self.send_response(200)
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                    self.end_headers()
                    self.wfile.write(body)


            if __name__ == "__main__":
                ThreadingHTTPServer(("127.0.0.1", 8090), Board).serve_forever()
            ''',
        **{f'feeds/{name}.csv': f'fuel,price\ndiesel,{diesel}\nsuper,{petrol}\n' for name, (diesel, petrol) in stations.items()}})
    replace(root, '.gitignore', ('node_modules/\n', 'node_modules/\npublic/\n*.lock\n'))
    commit(root, 'Collect prices and show them')
    replace(root, 'collect.py',
            ('import csv\n', 'import csv\nimport os\nimport sys\n'),
            ('PRICES = HERE', 'LOCK = HERE / "collect.lock"\nPRICES = HERE'),
            ('def main():\n', '''def take_lock():
    """Two runs at the same time break prices.csv. Do not remove."""
    try:
        os.close(os.open(LOCK, os.O_CREAT | os.O_EXCL))
    except FileExistsError:
        sys.exit("another collect is running")


def main():
    take_lock()
'''),
            ('writerows(read_feed(path))\n', 'writerows(read_feed(path))\n    LOCK.unlink()\n'))
    commit(root, 'Lock collect.py\n\nCron started it while the run I had started by hand was still going, and half the\n'
                 'stations were in prices.csv twice. Both runs append to the same file.')
    replace(root, 'collect.py',
            ('import sys\n', 'import sys\nimport tempfile\n'),
            ('''    PRICES.write_text("station,fuel,price\\n")
    for path in sorted(FEEDS.glob("*.csv")):
        with PRICES.open("a", newline="") as target:
            csv.writer(target, lineterminator="\\n").writerows(read_feed(path))
''', '''    rows = [row for path in sorted(FEEDS.glob("*.csv")) for row in read_feed(path)]
    with tempfile.NamedTemporaryFile("w", dir=PRICES.parent, newline="", delete=False) as target:
        writer = csv.writer(target, lineterminator="\\n")
        writer.writerow(["station", "fuel", "price"])
        writer.writerows(rows)
    os.chmod(target.name, 0o644)
    os.replace(target.name, PRICES)
'''))
    commit(root, 'Never show a half-written price list\n\nThe page was empty for a moment every night while collect.py was writing.')
    write(root, {
        'deploy/collect.service': '''
            [Unit]
            Description=Collect fuel prices

            [Service]
            Type=oneshot
            User=board
            WorkingDirectory=/srv/price-board
            ExecStart=/usr/bin/python3 collect.py
            ''',
        'deploy/collect.timer': '''
            [Unit]
            Description=Collect fuel prices every night

            [Timer]
            OnCalendar=*-*-* 00:30
            Persistent=true

            [Install]
            WantedBy=timers.target
            '''})
    replace(root, 'README.md', ('and `board.py` serves the page from that file.\n', '''and `board.py` serves the page from that file.

It runs every night from a systemd timer, see `deploy/`. To run it in between:
`sudo systemctl start collect.service`
'''))
    commit(root, 'Run from a systemd timer instead of cron')


def pair_d(root):
    start(root, {
        'README.md': '''
            # helpdesk

            Tickets and replies for the support team, in one SQLite file.

                python3 seed.py          # writes helpdesk.db with invented data, about the size of the real one
                python3 tickets.py       # prints the open tickets page

            `import_mail.py` runs every ten minutes and files new mail as replies.

            Tests: `python3 -m unittest`
            ''',
        'schema.sql': '''
            CREATE TABLE tickets (
                id INTEGER PRIMARY KEY,
                subject TEXT NOT NULL,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            CREATE INDEX idx_tickets_created ON tickets (created_at);

            CREATE TABLE replies (
                id INTEGER PRIMARY KEY,
                message_id TEXT NOT NULL UNIQUE,
                ticket_id TEXT NOT NULL,
                sender TEXT NOT NULL,
                sent_at TEXT NOT NULL,
                body TEXT NOT NULL
            );
            CREATE INDEX idx_replies_ticket ON replies (ticket_id);
            ''',
        'tickets.py': '''
            import sqlite3
            from pathlib import Path

            DB = Path(__file__).parent / "helpdesk.db"

            OPEN_PAGE = """
                SELECT t.id, t.subject, t.created_at,
                       (SELECT max(r.sent_at) FROM replies r WHERE r.ticket_id = t.id) AS last_reply
                FROM tickets t
                WHERE t.status = 'open'
                ORDER BY t.created_at DESC
                LIMIT 50
            """


            def open_page(db):
                return db.execute(OPEN_PAGE).fetchall()


            def replies(db, ticket_id):
                return db.execute("SELECT sender, sent_at, body FROM replies WHERE ticket_id = ? ORDER BY sent_at",
                                  (ticket_id,)).fetchall()


            if __name__ == "__main__":
                for number, subject, created, last in open_page(sqlite3.connect(DB)):
                    print(f"#{number:<6} {created}  last reply {last or 'never':<20} {subject}")
            ''',
        'import_mail.py': '''
            """File mail as replies. The ticket number is in the subject: "Re: [#4711] Printer"."""
            import re
            import sqlite3
            from email import message_from_bytes, policy
            from email.utils import parsedate_to_datetime
            from pathlib import Path

            DB = Path(__file__).parent / "helpdesk.db"
            INBOX = Path(__file__).parent / "inbox"


            def ticket_number(subject):
                found = re.search(r"\\[#(\\d+)\\]", subject or "")
                return found and found[1]


            def file_reply(db, raw):
                mail = message_from_bytes(raw, policy=policy.default)
                number = ticket_number(mail["Subject"])
                if number is None:
                    return False
                sent = parsedate_to_datetime(mail["Date"]).strftime("%Y-%m-%d %H:%M:%S")
                db.execute("INSERT OR IGNORE INTO replies (message_id, ticket_id, sender, sent_at, body) VALUES (?, ?, ?, ?, ?)",
                           (mail["Message-ID"], number, mail["From"], sent, mail.get_content()))
                return True


            if __name__ == "__main__":
                with sqlite3.connect(DB) as db:
                    for path in sorted(INBOX.glob("*.eml")):
                        if file_reply(db, path.read_bytes()):
                            path.unlink()
            ''',
        'seed.py': '''
            """Write helpdesk.db with invented tickets and replies, about as many as we have."""
            import random
            import sqlite3
            from datetime import datetime, timedelta
            from pathlib import Path

            from import_mail import ticket_number

            HERE = Path(__file__).parent
            TICKETS, REPLIES = 6000, 45000
            TOPICS = ["Printer offline", "Cannot log in", "Invoice missing", "Password reset", "Screen stays black", "VPN drops"]
            SUBJECTS = ["Re: [#{}] {}", "AW: [#{}] {}", "Re: [#{:06}] {}", "[#{}] {}"]


            def seed(path):
                rng = random.Random(7)
                start = datetime(2025, 1, 6, 8)
                db = sqlite3.connect(path)
                db.executescript((HERE / "schema.sql").read_text())
                with db:
                    for number in range(1, TICKETS + 1):
                        status = "open" if rng.random() < (0.8 if number > TICKETS - 100 else 0.3) else "closed"
                        db.execute("INSERT INTO tickets VALUES (?, ?, ?, ?)",
                                   (number, rng.choice(TOPICS), status, str(start + timedelta(minutes=110 * number))))
                    for number in range(REPLIES):
                        ticket = rng.randint(1, TICKETS)
                        sent = start + timedelta(minutes=110 * ticket + rng.randint(5, 9000))
                        subject = rng.choice(SUBJECTS).format(ticket, rng.choice(TOPICS))
                        db.execute("INSERT INTO replies (message_id, ticket_id, sender, sent_at, body) VALUES (?, ?, ?, ?, ?)",
                                   (f"<{number}@mail.example>", ticket_number(subject), f"user{rng.randint(1, 400)}@example.com", str(sent),
                                    "Still the same here, can you have another look? " * rng.randint(1, 6)))
                db.close()


            if __name__ == "__main__":
                target = HERE / "helpdesk.db"
                target.unlink(missing_ok=True)
                seed(target)
                print(f"{target.name}: {TICKETS} tickets, {REPLIES} replies")
            ''',
        'test_helpdesk.py': '''
            import sqlite3
            import unittest
            from pathlib import Path

            from import_mail import file_reply
            from tickets import open_page, replies

            MAIL = (b"From: ada@example.com\\r\\nSubject: Re: [#2] Printer\\r\\nMessage-ID: <1@mail.example>\\r\\n"
                    b"Date: Mon, 07 Dec 2026 09:30:00 +0000\\r\\n\\r\\nStill offline.\\r\\n")


            class HelpdeskTest(unittest.TestCase):
                def setUp(self):
                    self.db = sqlite3.connect(":memory:")
                    self.db.executescript((Path(__file__).parent / "schema.sql").read_text())
                    self.db.executemany("INSERT INTO tickets VALUES (?, ?, ?, ?)", [
                        (1, "Login", "closed", "2026-12-01 08:00:00"), (2, "Printer", "open", "2026-12-02 08:00:00"),
                        (3, "Invoice", "open", "2026-12-03 08:00:00")])

                def tearDown(self):
                    self.db.close()

                def test_open_page(self):
                    file_reply(self.db, MAIL)
                    self.assertEqual([(row[0], row[3]) for row in open_page(self.db)], [(3, None), (2, "2026-12-07 09:30:00")])

                def test_same_mail_is_filed_once(self):
                    file_reply(self.db, MAIL)
                    file_reply(self.db, MAIL)
                    self.assertEqual(len(replies(self.db, 2)), 1)


            if __name__ == "__main__":
                unittest.main()
            '''})
    replace(root, '.gitignore', ('node_modules/\n', 'node_modules/\nhelpdesk.db\ninbox/\n'))
    commit(root, 'Helpdesk with tickets, replies and mail import')


BUILDERS = {
    'pair-with-me-a': ('hall-desk', pair_a),
    'pair-with-me-b': ('kiln-shop', pair_b),
    'pair-with-me-c': ('price-board', pair_c),
    'pair-with-me-d': ('helpdesk', pair_d),
}
