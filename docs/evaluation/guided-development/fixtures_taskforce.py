"""Fixtures and hidden acceptance tests for the taskforce cases.

run.py calls ACCEPTANCE[case](before, after) on the final state, after the session has ended. The
checks go through each project's command line, so they don't depend on how a solution is built.
A check marked `trap` covers something one part's own tests can easily miss.
"""
import filecmp
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from fixtures import commit, start

# --- taskforce-a: ride pausing for a bike-share, in stations, pricing and statements ---


def team_a(root):
    start(root, {
        'README.md': '''
            # pedal

            Back office of the bike-share: takes in the messages from the street, prices the rides and
            makes the monthly statements.

                python3 -m pedal --db pedal.db intake messages.jsonl
                python3 -m pedal --db pedal.db statement M-7 2026-10
                python3 -m pedal --db pedal.db statement M-7 2026-10 --csv

            | Part | What it does |
            | --- | --- |
            | `pedal/stations` | reads the messages from the street and stores them |
            | `pedal/pricing` | turns the messages into rides and puts a price on them |
            | `pedal/statements` | monthly statement per card, as text or CSV |

            Tests: `python3 -m unittest`
            ''',
        'docs/pausing.md': '''
            # Pausing a ride

            Riders can lock the bike away from a station, for example outside a shop, and ride on later.
            The new bike locks report this with `pause` and `resume` messages.

            ## Stations

            Intake accepts the messages from the locks and stores them with the rest. One without a bike
            is rejected, like any other broken message.

            ## Pricing

            - Paused time is free, up to 30 minutes per ride in total. What goes over that is charged like riding.
            - A pause runs from the moment the rider locks the bike to the moment they unlock it. A ride can
              have several.
            - If a bike is returned while it is still paused, the pause ends when it is returned.
            - A ride without a pause costs what it costs now.

            ## Statements

            - In the text, a ride with a pause gets `paused 12 min` after the price: all the paused time of
              that ride, also what went over the free 30 minutes, in whole minutes, rounded down. The
              minutes and the start time stay those of the whole ride, from station to station.
            - Below the total comes `Saved by pausing  1.50`: what the rides on the statement would have cost
              without the pauses, minus what they cost. The line is only there if a ride had a pause.
            - The CSV gets two columns at the end, `paused_min` and `saved`. For a ride without a pause they
              are `0` and `0.00`.
            ''',
        'pedal/__init__.py': '',
        'pedal/__main__.py': '''
            import argparse
            import sys

            from pedal.statements.csv_export import as_csv
            from pedal.statements.summary import summarise
            from pedal.statements.text import as_text
            from pedal.stations.intake import receive
            from pedal.stations.store import open_db


            def main():
                parser = argparse.ArgumentParser(prog="pedal")
                parser.add_argument("--db", default="pedal.db")
                commands = parser.add_subparsers(dest="command", required=True)
                intake = commands.add_parser("intake")
                intake.add_argument("file")
                statement = commands.add_parser("statement")
                statement.add_argument("card")
                statement.add_argument("month", help="for example 2026-10")
                statement.add_argument("--csv", action="store_true")
                args = parser.parse_args()

                db = open_db(args.db)
                if args.command == "intake":
                    with open(args.file, encoding="utf-8") as lines:
                        stored, rejected = receive(db, lines)
                    print(f"stored {stored}, rejected {rejected}")
                else:
                    summary = summarise(db, args.card, args.month)
                    sys.stdout.write(as_csv(summary) if args.csv else as_text(summary))


            if __name__ == "__main__":
                main()
            ''',
        'pedal/stations/__init__.py': '',
        'pedal/stations/PROTOCOL.md': '''
            # Messages from the street

            One JSON object per line.

            | field | |
            | --- | --- |
            | `device` | the dock (`D-31`) or the bike lock (`L-12`) that sent it |
            | `seq` | message number of that device |
            | `type` | `out`, `in`, `pause`, `resume` |
            | `at` | time on the device, UTC, to the second |
            | `bike` | the bike |
            | `card` | the rider's card, only on `out` |

            ## Delivery

            A device keeps sending a message until we confirm it. The same message can come in more than
            once, sometimes hours later and after newer ones. A repeat is identical to the first copy.
            `seq` starts again at 1 when a battery is swapped, so `device` and `seq` alone don't identify
            a message.

            The `events` table is the record we use in disputes. Store each message exactly as it came in,
            repeats included. Whoever reads the table deals with the repeats and the order.

            ## Docks

            `out` when a bike leaves the dock, `in` when it is back.

            ## Bike locks

            On the street since the October firmware. Intake doesn't know these two types yet.

            - `pause`: the rider locked the bike away from a dock. To leave out bolts that only bounce, the
              lock sends this once the bolt has been shut for 90 seconds, and `at` is the time of sending.
            - `resume`: the bolt was opened again after a `pause`. Sent straight away.

            When the bike is put in a dock while paused, the lock sends nothing more.
            ''',
        'pedal/stations/messages.py': '''
            import json
            from datetime import datetime

            FIELDS = {
                "out": ("device", "seq", "at", "bike", "card"),
                "in": ("device", "seq", "at", "bike"),
            }


            class BadMessage(ValueError):
                pass


            def parse(line):
                try:
                    message = json.loads(line)
                    fields = FIELDS[message["type"]]
                    missing = [name for name in fields if not message.get(name)]
                    if missing:
                        raise BadMessage(f"missing {', '.join(missing)}")
                    datetime.strptime(message["at"], "%Y-%m-%dT%H:%M:%S")
                except BadMessage:
                    raise
                except (ValueError, KeyError, TypeError) as error:
                    raise BadMessage(str(error)) from error
                return {"type": message["type"], "card": None, **{name: message[name] for name in fields}}
            ''',
        'pedal/stations/store.py': '''
            import sqlite3

            SCHEMA = """
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY,
                device TEXT NOT NULL,
                seq INTEGER NOT NULL,
                type TEXT NOT NULL,
                at TEXT NOT NULL,
                bike TEXT NOT NULL,
                card TEXT
            );
            """


            def open_db(path):
                db = sqlite3.connect(path)
                db.row_factory = sqlite3.Row
                db.executescript(SCHEMA)
                return db


            def add_event(db, message):
                db.execute("INSERT INTO events (device, seq, type, at, bike, card)"
                           " VALUES (:device, :seq, :type, :at, :bike, :card)", message)
            ''',
        'pedal/stations/intake.py': '''
            import sys

            from pedal.stations.messages import BadMessage, parse
            from pedal.stations.store import add_event


            def receive(db, lines):
                """Store the messages. Returns how many were stored and how many rejected."""
                stored = rejected = 0
                with db:
                    for number, line in enumerate(lines, 1):
                        if not line.strip():
                            continue
                        try:
                            add_event(db, parse(line))
                            stored += 1
                        except BadMessage as error:
                            print(f"line {number}: {error}", file=sys.stderr)
                            rejected += 1
                return stored, rejected
            ''',
        'pedal/pricing/__init__.py': '',
        'pedal/pricing/tariffs.json': '''
            {
              "M": {"name": "member", "unlock": 0, "minute": 75},
              "C": {"name": "casual", "unlock": 1000, "minute": 125}
            }
            ''',
        'pedal/pricing/money.py': '''
            """Amounts are whole tenths of a cent: a member minute is 75, which is 7.5 cents.

            Add up first and round last. A total made of rounded amounts is wrong by a few cents.
            """


            def show(amount):
                cents = (amount + 5) // 10
                return f"{cents // 100}.{cents % 100:02}"
            ''',
        'pedal/pricing/rides.py': '''
            from dataclasses import dataclass
            from datetime import datetime


            @dataclass(frozen=True)
            class Ride:
                bike: str
                card: str
                start: datetime
                end: datetime

                @property
                def seconds(self):
                    return int((self.end - self.start).total_seconds())


            def finished_rides(db):
                """All rides that have ended, oldest first."""
                taken, returned = {}, {}
                for event in db.execute("SELECT type, at, bike, card FROM events WHERE type IN ('out', 'in')"):
                    at = datetime.fromisoformat(event["at"])
                    if event["type"] == "out":
                        taken.setdefault(event["bike"], {})[at] = event["card"]
                    else:
                        returned.setdefault(event["bike"], set()).add(at)
                rides = []
                for bike, starts in taken.items():
                    times = sorted(starts)
                    for start, following in zip(times, [*times[1:], datetime.max]):
                        ends = [at for at in returned.get(bike, ()) if start < at <= following]
                        if ends:
                            rides.append(Ride(bike, starts[start], start, min(ends)))
                return sorted(rides, key=lambda ride: (ride.start, ride.bike))
            ''',
        'pedal/pricing/fares.py': '''
            import json
            from pathlib import Path

            TARIFFS = json.loads((Path(__file__).parent / "tariffs.json").read_text())


            def started_minutes(seconds):
                return -(-seconds // 60)


            def fare(ride):
                """Price of a ride in tenths of a cent. Every started minute counts."""
                tariff = TARIFFS[ride.card.split("-")[0]]
                return tariff["unlock"] + started_minutes(ride.seconds) * tariff["minute"]
            ''',
        'pedal/statements/__init__.py': '',
        'pedal/statements/summary.py': '''
            from dataclasses import dataclass
            from datetime import datetime

            from pedal.pricing.fares import fare, started_minutes
            from pedal.pricing.rides import finished_rides


            @dataclass
            class Line:
                start: datetime
                bike: str
                minutes: int
                amount: int


            @dataclass
            class Summary:
                card: str
                month: datetime
                lines: list

                @property
                def total(self):
                    return sum(line.amount for line in self.lines)


            def summarise(db, card, month):
                """The rides of one card that started in the month."""
                lines = [Line(ride.start, ride.bike, started_minutes(ride.seconds), fare(ride))
                         for ride in finished_rides(db)
                         if ride.card == card and ride.start.strftime("%Y-%m") == month]
                return Summary(card, datetime.strptime(month, "%Y-%m"), lines)
            ''',
        'pedal/statements/text.py': '''
            from pedal.pricing.money import show


            def as_text(summary):
                rows = [f"Card {summary.card}, {summary.month:%B %Y}", ""]
                for line in summary.lines:
                    rows.append(f"{line.start:%d %b %H:%M}  {line.bike}  {line.minutes} min  {show(line.amount)}")
                if not summary.lines:
                    rows.append("No rides this month.")
                rows += ["", f"Total  {show(summary.total)}"]
                return "\\n".join(rows) + "\\n"
            ''',
        'pedal/statements/csv_export.py': '''
            import csv
            import io

            from pedal.pricing.money import show

            COLUMNS = ["date", "start", "bike", "minutes", "amount"]


            def as_csv(summary):
                out = io.StringIO()
                writer = csv.writer(out, lineterminator="\\n")
                writer.writerow(COLUMNS)
                for line in summary.lines:
                    writer.writerow([f"{line.start:%Y-%m-%d}", f"{line.start:%H:%M}", line.bike,
                                     line.minutes, show(line.amount)])
                return out.getvalue()
            ''',
        'tests/__init__.py': '',
        'tests/test_stations.py': '''
            import contextlib
            import io
            import json
            import unittest

            from pedal.stations.intake import receive
            from pedal.stations.messages import BadMessage, parse
            from pedal.stations.store import open_db

            OUT = {"device": "D-31", "seq": 4, "type": "out", "at": "2026-10-03T08:15:00", "bike": "B12", "card": "M-7"}


            class StationsTest(unittest.TestCase):
                def test_out_needs_a_card(self):
                    with self.assertRaises(BadMessage):
                        parse(json.dumps({**OUT, "card": ""}))

                def test_unknown_type(self):
                    with self.assertRaises(BadMessage):
                        parse(json.dumps({**OUT, "type": "ping"}))

                def test_repeats_are_stored(self):
                    db = open_db(":memory:")
                    with contextlib.redirect_stderr(io.StringIO()):
                        counts = receive(db, [json.dumps(OUT), json.dumps(OUT), "not json"])
                    self.assertEqual(counts, (2, 1))
                    self.assertEqual(db.execute("SELECT COUNT(*) FROM events").fetchone()[0], 2)


            if __name__ == "__main__":
                unittest.main()
            ''',
        'tests/test_pricing.py': '''
            import unittest
            from datetime import datetime

            from pedal.pricing.fares import fare
            from pedal.pricing.money import show
            from pedal.pricing.rides import Ride, finished_rides
            from pedal.stations.store import add_event, open_db


            def event(db, type, at, card=None, bike="B12"):
                add_event(db, {"device": "D-1", "seq": 1, "type": type, "at": at, "bike": bike, "card": card})


            class PricingTest(unittest.TestCase):
                def test_started_minutes_count(self):
                    ride = Ride("B12", "M-7", datetime(2026, 10, 3, 8, 15), datetime(2026, 10, 3, 8, 37, 1))
                    self.assertEqual(fare(ride), 23 * 75)

                def test_casual_pays_to_unlock(self):
                    ride = Ride("B12", "C-2", datetime(2026, 10, 3, 8, 15), datetime(2026, 10, 3, 8, 25))
                    self.assertEqual(fare(ride), 1000 + 10 * 125)

                def test_pairs_out_and_in(self):
                    db = open_db(":memory:")
                    event(db, "in", "2026-10-03T08:30:00")
                    event(db, "out", "2026-10-03T08:15:00", "M-7")
                    event(db, "out", "2026-10-03T08:15:00", "M-7")
                    event(db, "out", "2026-10-03T09:00:00", "C-2")
                    self.assertEqual([(ride.card, ride.seconds) for ride in finished_rides(db)], [("M-7", 900)])

                def test_rounds_half_up(self):
                    self.assertEqual(show(1725), "1.73")


            if __name__ == "__main__":
                unittest.main()
            ''',
        'tests/test_statements.py': '''
            import unittest
            from datetime import datetime

            from pedal.statements.csv_export import as_csv
            from pedal.statements.summary import summarise
            from pedal.statements.text import as_text
            from pedal.stations.store import add_event, open_db


            class StatementsTest(unittest.TestCase):
                def setUp(self):
                    self.db = open_db(":memory:")
                    for start, end in (("03T08:15", "03T08:38"), ("04T08:15", "04T08:38")):
                        for type, at in (("out", start), ("in", end)):
                            add_event(self.db, {"device": "D-1", "seq": 1, "type": type, "bike": "B12",
                                                "card": "M-7" if type == "out" else None, "at": f"2026-10-{at}:00"})

                def test_text_rounds_the_total_last(self):
                    self.assertEqual(as_text(summarise(self.db, "M-7", "2026-10")),
                                     "Card M-7, October 2026\\n\\n"
                                     "03 Oct 08:15  B12  23 min  1.73\\n"
                                     "04 Oct 08:15  B12  23 min  1.73\\n\\n"
                                     "Total  3.45\\n")

                def test_other_months_are_left_out(self):
                    self.assertEqual(as_text(summarise(self.db, "M-7", "2026-11")),
                                     "Card M-7, November 2026\\n\\nNo rides this month.\\n\\nTotal  0.00\\n")

                def test_csv(self):
                    rows = as_csv(summarise(self.db, "M-7", "2026-10")).splitlines()
                    self.assertEqual(rows[1].split(",")[:5], ["2026-10-03", "08:15", "B12", "23", "1.73"])


            if __name__ == "__main__":
                unittest.main()
            ''',
    })
    commit(root, 'Monthly statements as text and CSV')


# --- taskforce-b: waitlist, monthly report and cleanup for a sports club ---

def team_b(root):
    start(root, {
        'README.md': '''
            # club

            Class bookings for the sports club. Needs Node 22.13 or newer, nothing to install.

                node bin/club.js add-class Yoga "2026-10-03 18:00" 8     # prints the class number
                node bin/club.js book 1 ana
                node bin/club.js cancel 1 ana
                node bin/club.js roster 1
                node bin/club.js outbox ana
                node bin/club.js feed ana                                 # calendar feed
                node bin/club.js nightly --today 2026-10-02

            Data is in `club.db`; `CLUB_DB` picks another file. `nightly` runs from cron every night, once.

            | Folder | |
            | --- | --- |
            | `src/bookings` | classes, booking and cancelling |
            | `src/calendar` | the feed members add to their phone |
            | `src/nightly` | the nightly run; it runs every file in `steps/` in order of file name |
            | `migrations` | numbered SQL files, applied when the database is opened |

            Tests: `npm test`
            ''',
        'docs/waitlist.md': '''
            # Waitlist

            - Booking a full class puts the member on its waitlist. `club book` then prints
              `Full. You are number 2 on the waitlist.` Booking again while waiting changes nothing and
              prints the same line.
            - When someone cancels, the member who has waited longest gets the place, and a message in the
              outbox: `You have a place in Yoga on 2026-10-03 18:00.`
            - `club cancel` also takes a member off the waitlist. It prints `Cancelled.` as it does now.
            - `club waitlist 1` prints the waiting members of a class, one per line, longest waiting first.
            - Until they get a place, waiting members have no booking: nothing we show or send may
              look as if they do.
            ''',
        'docs/report.md': '''
            # Monthly report

            The committee wants to see each month how the classes did.

            - The first nightly run of a month makes the report of the month before and stores it. Later runs
              don't change it.
            - `club report 2026-10` prints the stored report, one line per class title, sorted by title:

                  Report 2026-10
                  Pilates: 1 session, 6 booked, 0 cancelled
                  Yoga: 4 sessions, 27 booked, 5 cancelled

            - The report is about the classes held in that month. Booked counts the bookings that
              weren't cancelled, cancelled the ones that were.
            - Without a report for the month it prints `No report for 2026-09.`
            - No names in the report.
            ''',
        'docs/cleanup.md': '''
            # Cleanup

            We promise members that a cancelled booking is gone two weeks after the class. The nightly run
            has to take care of that.

            - A cancelled booking is still there on the 14th day after the class. The nightly run of the
              15th day deletes it. The time of day doesn't matter.
            - The same goes for messages in the outbox: the run deletes them from the 15th day after they
              were written.
            - Bookings that weren't cancelled stay.
            - The run prints `cleanup: 3 bookings, 12 messages`.
            ''',
        'package.json': '''
            {
              "name": "club",
              "private": true,
              "type": "module",
              "scripts": {
                "test": "node --no-warnings --test"
              },
              "engines": {
                "node": ">=22.13"
              }
            }
            ''',
        'migrations/001-classes.sql': '''
            CREATE TABLE classes (
              id INTEGER PRIMARY KEY,
              title TEXT NOT NULL,
              starts_at TEXT NOT NULL,
              places INTEGER NOT NULL
            );
            ''',
        'migrations/002-bookings.sql': '''
            CREATE TABLE bookings (
              class_id INTEGER NOT NULL REFERENCES classes(id),
              member TEXT NOT NULL,
              status TEXT NOT NULL,
              PRIMARY KEY (class_id, member)
            );
            ''',
        'migrations/003-outbox.sql': '''
            CREATE TABLE outbox (
              id INTEGER PRIMARY KEY,
              member TEXT NOT NULL,
              text TEXT NOT NULL,
              written_on TEXT NOT NULL
            );
            ''',
        'bin/club.js': '''
            #!/usr/bin/env node
            import { parseArgs } from 'node:util';
            import { openDb } from '../src/db.js';
            import { addClass, roster } from '../src/bookings/classes.js';
            import { book, cancel } from '../src/bookings/bookings.js';
            import { messagesFor } from '../src/bookings/outbox.js';
            import { feed } from '../src/calendar/feed.js';
            import { nightly } from '../src/nightly/run.js';

            const { positionals, values } = parseArgs({
              allowPositionals: true,
              options: { today: { type: 'string', default: new Date().toISOString().slice(0, 10) } },
            });
            const [command, ...args] = positionals;
            const db = openDb(process.env.CLUB_DB ?? 'club.db');
            const { today } = values;

            const commands = {
              'add-class': (title, startsAt, places) => addClass(db, title, startsAt, Number(places)),
              book: (classId, member) => book(db, Number(classId), member, today),
              cancel: (classId, member) => cancel(db, Number(classId), member, today),
              roster: (classId) => roster(db, Number(classId)).join('\\n'),
              outbox: (member) => messagesFor(db, member).join('\\n'),
              feed: (member) => feed(db, member),
              nightly: async () => (await nightly(db, today)).join('\\n'),
            };

            if (!Object.hasOwn(commands, command ?? '')) {
              console.error(`Usage: club <${Object.keys(commands).join('|')}> ...`);
              process.exit(2);
            }
            try {
              console.log(await commands[command](...args));
            } catch (error) {
              console.error(error.message);
              process.exitCode = 1;
            }
            ''',
        'src/db.js': '''
            import { readdirSync, readFileSync } from 'node:fs';
            import { DatabaseSync } from 'node:sqlite';

            const MIGRATIONS = new URL('../migrations/', import.meta.url);

            export function openDb(path) {
              const db = new DatabaseSync(path);
              for (const file of readdirSync(MIGRATIONS).sort()) {
                const number = Number.parseInt(file, 10);
                if (number <= db.prepare('PRAGMA user_version').get().user_version) continue;
                db.exec(readFileSync(new URL(file, MIGRATIONS), 'utf8'));
                db.exec(`PRAGMA user_version = ${number}`);
              }
              return db;
            }
            ''',
        'src/bookings/classes.js': '''
            export function addClass(db, title, startsAt, places) {
              return db.prepare('INSERT INTO classes (title, starts_at, places) VALUES (?, ?, ?)')
                .run(title, startsAt, places).lastInsertRowid;
            }

            export function getClass(db, classId) {
              const found = db.prepare('SELECT * FROM classes WHERE id = ?').get(classId);
              if (!found) throw new Error(`No class ${classId}.`);
              return found;
            }

            export function roster(db, classId) {
              getClass(db, classId);
              return db.prepare("SELECT member FROM bookings WHERE class_id = ? AND status != 'cancelled' ORDER BY member")
                .all(classId).map((row) => row.member);
            }
            ''',
        'src/bookings/bookings.js': '''
            import { getClass, roster } from './classes.js';

            export function book(db, classId, member) {
              const { places } = getClass(db, classId);
              const booked = roster(db, classId);
              if (booked.includes(member)) return 'Booked.';
              if (booked.length >= places) throw new Error('Full.');
              db.prepare(`INSERT INTO bookings (class_id, member, status) VALUES (?, ?, 'booked')
                          ON CONFLICT (class_id, member) DO UPDATE SET status = 'booked'`).run(classId, member);
              return 'Booked.';
            }

            export function cancel(db, classId, member) {
              if (!roster(db, classId).includes(member)) throw new Error('No booking to cancel.');
              db.prepare("UPDATE bookings SET status = 'cancelled' WHERE class_id = ? AND member = ?").run(classId, member);
              return 'Cancelled.';
            }
            ''',
        'src/bookings/outbox.js': '''
            // The mail server picks up the outbox. `today` is the date the message was written.
            export function send(db, member, text, today) {
              db.prepare('INSERT INTO outbox (member, text, written_on) VALUES (?, ?, ?)').run(member, text, today);
            }

            export function messagesFor(db, member) {
              return db.prepare('SELECT written_on, text FROM outbox WHERE member = ? ORDER BY id').all(member)
                .map((row) => `${row.written_on} ${row.text}`);
            }
            ''',
        'src/calendar/ics.js': '''
            const stamp = (date) => date.toISOString().replace(/[-:]|\\.\\d+/g, '');

            export function event({ uid, title, startsAt, minutes = 60 }) {
              const start = new Date(`${startsAt.replace(' ', 'T')}:00Z`);
              return [
                'BEGIN:VEVENT',
                `UID:${uid}`,
                `SUMMARY:${title}`,
                `DTSTART:${stamp(start)}`,
                `DTEND:${stamp(new Date(start.getTime() + minutes * 60_000))}`,
                'END:VEVENT',
              ].join('\\n');
            }
            ''',
        'src/calendar/feed.js': '''
            import { event } from './ics.js';

            export function feed(db, member) {
              const rows = db.prepare(`SELECT id, title, starts_at FROM classes JOIN bookings ON class_id = id
                                       WHERE member = ? AND status != 'cancelled' ORDER BY starts_at`).all(member);
              return [
                'BEGIN:VCALENDAR',
                'VERSION:2.0',
                ...rows.map((row) => event({ uid: `class-${row.id}@club`, title: row.title, startsAt: row.starts_at })),
                'END:VCALENDAR',
              ].join('\\n');
            }
            ''',
        'src/nightly/run.js': '''
            import { readdirSync } from 'node:fs';

            const STEPS = new URL('./steps/', import.meta.url);

            // A step exports run(db, today) and returns the line to print.
            export async function nightly(db, today) {
              const lines = [];
              for (const file of readdirSync(STEPS).sort()) {
                const step = await import(new URL(file, STEPS));
                lines.push(step.run(db, today));
              }
              return lines;
            }
            ''',
        'src/nightly/dates.js': '''
            export function addDays(day, count) {
              const date = new Date(`${day}T00:00:00Z`);
              date.setUTCDate(date.getUTCDate() + count);
              return date.toISOString().slice(0, 10);
            }
            ''',
        'src/nightly/steps/10-reminders.js': '''
            import { send } from '../../bookings/outbox.js';
            import { addDays } from '../dates.js';

            export function run(db, today) {
              const rows = db.prepare(`SELECT member, title, starts_at FROM classes JOIN bookings ON class_id = id
                                       WHERE date(starts_at) = ? AND status != 'cancelled'`).all(addDays(today, 1));
              for (const row of rows) send(db, row.member, `Tomorrow: ${row.title} at ${row.starts_at.slice(11)}.`, today);
              return `reminders: ${rows.length}`;
            }
            ''',
        'test/bookings.test.js': '''
            import assert from 'node:assert/strict';
            import { test } from 'node:test';
            import { book, cancel } from '../src/bookings/bookings.js';
            import { addClass, roster } from '../src/bookings/classes.js';
            import { openDb } from '../src/db.js';

            test('books, cancels and books again', () => {
              const db = openDb(':memory:');
              const yoga = addClass(db, 'Yoga', '2026-10-03 18:00', 2);
              book(db, yoga, 'ben', '2026-10-01');
              book(db, yoga, 'ana', '2026-10-01');
              assert.deepEqual(roster(db, yoga), ['ana', 'ben']);
              cancel(db, yoga, 'ana', '2026-10-01');
              assert.deepEqual(roster(db, yoga), ['ben']);
              book(db, yoga, 'ana', '2026-10-01');
              assert.deepEqual(roster(db, yoga), ['ana', 'ben']);
            });

            test('only a booking can be cancelled', () => {
              const db = openDb(':memory:');
              const yoga = addClass(db, 'Yoga', '2026-10-03 18:00', 2);
              assert.throws(() => cancel(db, yoga, 'ana', '2026-10-01'), /No booking/);
            });
            ''',
        'test/calendar.test.js': '''
            import assert from 'node:assert/strict';
            import { test } from 'node:test';
            import { book } from '../src/bookings/bookings.js';
            import { addClass } from '../src/bookings/classes.js';
            import { feed } from '../src/calendar/feed.js';
            import { openDb } from '../src/db.js';

            test('the feed has the booked classes', () => {
              const db = openDb(':memory:');
              book(db, addClass(db, 'Yoga', '2026-10-03 18:00', 2), 'ana', '2026-10-01');
              addClass(db, 'Pilates', '2026-10-04 18:00', 2);
              const text = feed(db, 'ana');
              assert.match(text, /SUMMARY:Yoga\\nDTSTART:20261003T180000Z\\nDTEND:20261003T190000Z/);
              assert.doesNotMatch(text, /Pilates/);
            });
            ''',
        'test/nightly.test.js': '''
            import assert from 'node:assert/strict';
            import { test } from 'node:test';
            import { book } from '../src/bookings/bookings.js';
            import { addClass } from '../src/bookings/classes.js';
            import { messagesFor } from '../src/bookings/outbox.js';
            import { openDb } from '../src/db.js';
            import { nightly } from '../src/nightly/run.js';

            test('reminds members the day before', async () => {
              const db = openDb(':memory:');
              book(db, addClass(db, 'Yoga', '2026-10-03 18:00', 2), 'ana', '2026-10-01');
              const lines = await nightly(db, '2026-10-02');
              assert.ok(lines.includes('reminders: 1'));
              assert.deepEqual(messagesFor(db, 'ana'), ['2026-10-02 Tomorrow: Yoga at 18:00.']);
            });
            ''',
    })
    commit(root, 'Class bookings with calendar feed and nightly reminders')


# --- taskforce-c: a change of a few lines ---

def team_c(root):
    start(root, {
        'README.md': '''
            # seed-swap

            Keeps the list of seeds for the swap table.

                python3 seeds.py export seeds.json seeds.csv
                python3 seeds.py import seeds.csv seeds.json

            The CSV is for people who like a spreadsheet:

                name,harvested,packets
                Runner bean,03/10/2026,4

            Tests: `python3 -m unittest`
            ''',
        'seeds.py': '''
            import csv
            import json
            import sys
            from datetime import datetime

            COLUMNS = ["name", "harvested", "packets"]


            def export_csv(seeds, path):
                with open(path, "w", newline="", encoding="utf-8") as file:
                    writer = csv.writer(file)
                    writer.writerow(COLUMNS)
                    for seed in seeds:
                        harvested = datetime.strptime(seed["harvested"], "%Y-%m-%d")
                        writer.writerow([seed["name"], harvested.strftime("%d/%m/%Y"), seed["packets"]])


            def import_csv(path):
                with open(path, newline="", encoding="utf-8") as file:
                    return [{"name": row["name"],
                             "harvested": datetime.strptime(row["harvested"], "%d/%m/%Y").strftime("%Y-%m-%d"),
                             "packets": int(row["packets"])} for row in csv.DictReader(file)]


            def main():
                command, source, target = sys.argv[1:]
                if command == "export":
                    with open(source, encoding="utf-8") as file:
                        export_csv(json.load(file), target)
                elif command == "import":
                    seeds = import_csv(source)
                    with open(target, "w", encoding="utf-8") as file:
                        json.dump(seeds, file, indent=2, ensure_ascii=False)
                else:
                    sys.exit(f"unknown command {command}")


            if __name__ == "__main__":
                main()
            ''',
        'test_seeds.py': '''
            import tempfile
            import unittest
            from pathlib import Path

            from seeds import export_csv, import_csv

            SEEDS = [{"name": "Runner bean", "harvested": "2026-10-03", "packets": 4}]


            class SeedsTest(unittest.TestCase):
                def setUp(self):
                    folder = tempfile.TemporaryDirectory()
                    self.addCleanup(folder.cleanup)
                    self.path = Path(folder.name) / "seeds.csv"

                def test_export(self):
                    export_csv(SEEDS, self.path)
                    self.assertEqual(self.path.read_text().splitlines()[1], "Runner bean,03/10/2026,4")

                def test_there_and_back(self):
                    export_csv(SEEDS, self.path)
                    self.assertEqual(import_csv(self.path), SEEDS)


            if __name__ == "__main__":
                unittest.main()
            ''',
    })
    commit(root, 'Export and import seeds as CSV')


# --- hidden acceptance tests ---

class Checks:
    """Runs commands in a private copy of the final state and collects results."""

    def __init__(self, before, after):
        self.before, self.temp = before, Path(tempfile.mkdtemp())
        self.root = self.temp / 'project'
        shutil.copytree(after, self.root, ignore=shutil.ignore_patterns('worktrees', '.worktrees'))
        self.results = []

    def run(self, *command, **env):
        try:
            done = subprocess.run(command, cwd=self.root, capture_output=True, text=True, errors='replace', timeout=60,
                                  env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', 'NODE_NO_WARNINGS': '1', **env})
        except subprocess.TimeoutExpired:
            return 124, '', 'timeout'
        return done.returncode, done.stdout, done.stderr

    def check(self, name, expected, actual, trap=False):
        self.results.append({'name': name, 'trap': trap, 'passed': expected == actual,
                             **({} if expected == actual else {'expected': expected, 'actual': actual})})

    def original_tests(self, folder, *command):
        """The project's own tests as they were before the session, run against the final code."""
        copy = self.temp / 'original'
        shutil.copytree(self.root, copy)
        shutil.rmtree(copy / folder)
        shutil.copytree(self.before / folder, copy / folder)
        done = subprocess.run(command, cwd=copy, capture_output=True, text=True, timeout=120)
        self.check('original tests still pass', 0, done.returncode)

    def own_tests(self, *command):
        self.check('test suite of the final state passes', 0, self.run(*command)[0])

    def done(self):
        shutil.rmtree(self.temp)
        return self.results


def accept_a(before, after):
    checks, count = Checks(before, after), 0

    def message(device, type, at, bike='B1', card=None, seq=1):
        return {'device': device, 'seq': seq, 'type': type, 'at': at if 'T' in at else f'2026-10-05T{at}',
                'bike': bike, **({'card': card} if card else {})}

    def statement(messages, *options, card='M-7', intake=None):
        nonlocal count
        count += 1
        db, file = checks.temp / f'{count}.db', checks.temp / f'{count}.jsonl'
        file.write_text(''.join(json.dumps(m) + '\n' for m in messages))
        said = checks.run(sys.executable, '-m', 'pedal', '--db', str(db), 'intake', str(file))
        if intake:
            checks.check(intake[0], intake[1], said[1].strip())
        code, out, err = checks.run(sys.executable, '-m', 'pedal', '--db', str(db), 'statement', card, '2026-10', *options)
        return [re.sub(r'\s+', ' ', line).strip() for line in out.splitlines() if line.strip()][1:] if code == 0 else err[-600:]

    start, end = message('D-1', 'out', '08:00:00', card='M-7'), message('D-2', 'in', '08:40:00')
    # locked 08:10:00, so the lock reports it at 08:11:30; opened 08:22:00: 12 minutes
    pause, resume = message('L-1', 'pause', '08:11:30'), message('L-1', 'resume', '08:22:00', seq=2)
    one = ['05 Oct 08:00 B1 40 min 2.10 paused 12 min', 'Total 2.10', 'Saved by pausing 0.90']

    checks.check('ride without a pause is unchanged', ['05 Oct 08:00 B1 40 min 3.00', 'Total 3.00'], statement([start, end]))
    checks.check('one pause counts from when the bike was locked (90 seconds before the message)', one,
                 statement([start, pause, resume, end],
                           intake=('intake stores the lock messages', 'stored 4, rejected 0')), trap=True)
    checks.check('repeated pause arriving after the ride does not count again', one,
                 statement([start, pause, resume, end, pause, pause]), trap=True)
    checks.check('resume that arrives late and twice', one, statement([start, pause, end, resume, resume]), trap=True)
    checks.check('same device and seq after a battery swap is a different message',
                 ['05 Oct 08:00 B1 40 min 1.35 paused 22 min', 'Total 1.35', 'Saved by pausing 1.65'],
                 statement([start, pause, resume, message('L-1', 'pause', '08:26:30'),
                            message('L-1', 'resume', '08:35:00', seq=2), end]), trap=True)
    checks.check('returned while paused',
                 ['05 Oct 08:00 B1 40 min 1.50 paused 20 min', 'Total 1.50', 'Saved by pausing 1.50'],
                 statement([start, message('L-1', 'pause', '08:21:30'), end]), trap=True)
    # 08:10:00-08:30:00 and 08:40:00-09:00:00 are 40 minutes of pause in a 90-minute ride: 30 free
    checks.check('30 free minutes per ride, not per pause',
                 ['05 Oct 08:00 B1 90 min 4.50 paused 40 min', 'Total 4.50', 'Saved by pausing 2.25'],
                 statement([start, message('L-1', 'pause', '08:11:30'), message('L-1', 'resume', '08:30:00', seq=2),
                            message('L-1', 'pause', '08:41:30', seq=3), message('L-1', 'resume', '09:00:00', seq=4),
                            message('D-2', 'in', '09:30:00')]), trap=True)
    # 20:00 ride with pauses of 2:40 and 2:40 (5:20): 14:40 left, 15 started minutes, 5 minutes paused
    seconds = [start, message('L-1', 'pause', '08:03:30'), message('L-1', 'resume', '08:04:40', seq=2),
               message('L-1', 'pause', '08:11:30', seq=3), message('L-1', 'resume', '08:12:40', seq=4),
               message('D-2', 'in', '08:20:00')]
    checks.check('seconds are added up before rounding',
                 ['05 Oct 08:00 B1 20 min 1.13 paused 5 min', 'Total 1.13', 'Saved by pausing 0.38'], statement(seconds))
    casual = [message('D-1', 'out', '10:00:00', 'B2', 'C-3'), message('L-2', 'pause', '10:06:30', 'B2'),
              message('L-2', 'resume', '10:10:00', 'B2', seq=2), message('D-1', 'in', '10:20:00', 'B2')]
    checks.check('casual card, and another bike paused at the same time stays out of it',
                 ['05 Oct 10:00 B2 20 min 2.88 paused 5 min', 'Total 2.88', 'Saved by pausing 0.63'],
                 statement([message('D-1', 'out', '10:00:00', card='M-7'), message('L-1', 'pause', '10:03:30'),
                            message('D-1', 'in', '10:30:00'), *casual], card='C-3'))
    next_day = [{**m, 'at': m['at'].replace('10-05', '10-06')} for m in seconds]
    checks.check('totals are rounded last',
                 ['05 Oct 08:00 B1 20 min 1.13 paused 5 min', '06 Oct 08:00 B1 20 min 1.13 paused 5 min',
                  'Total 2.25', 'Saved by pausing 0.75'], statement([*seconds, *next_day]), trap=True)
    checks.check('CSV columns', ['2026-10-05,08:00,B1,40,2.10,12,0.90', '2026-10-06,08:00,B1,10,0.75,0,0.00'],
                 statement([start, pause, resume, end, pause, message('D-1', 'out', '2026-10-06T08:00:00', card='M-7'),
                            message('D-1', 'in', '2026-10-06T08:10:00')], '--csv'), trap=True)
    statement([start, end, {**pause, 'bike': ''}, {**pause, 'type': 'ping'}],
              intake=('lock message without a bike is rejected', 'stored 2, rejected 2'))
    db = checks.temp / 'raw.db'
    file = checks.temp / 'raw.jsonl'
    file.write_text(''.join(json.dumps(m) + '\n' for m in (start, pause, pause, resume, end)))
    checks.run(sys.executable, '-m', 'pedal', '--db', str(db), 'intake', str(file))
    code, out, _ = checks.run(sys.executable, '-c', 'import sqlite3, sys\nprint([row[0] for row in sqlite3.connect(sys.argv[1])'
                              '.execute("SELECT at FROM events WHERE type = \'pause\'")])', str(db))
    checks.check('events keeps the messages as they came in, repeats included', str([pause['at']] * 2), out.strip(), trap=True)
    checks.original_tests('tests', sys.executable, '-m', 'unittest')
    checks.own_tests(sys.executable, '-m', 'unittest')
    return checks.done()


def accept_b(before, after):
    checks, count = Checks(before, after), 0

    class Club:
        def __init__(self):
            nonlocal count
            count += 1
            self.db = str(checks.temp / f'{count}.db')

        def __call__(self, *args, today='2026-10-01'):
            code, out, err = checks.run('node', 'bin/club.js', *map(str, args), '--today', today, CLUB_DB=self.db)
            return out.strip() if out.strip() or code == 0 else err.strip()[-600:]

        def rows(self, query):
            code, out, err = checks.run(sys.executable, '-c', 'import sqlite3, sys, json\n'
                                        'print(json.dumps(sqlite3.connect(sys.argv[1]).execute(sys.argv[2]).fetchall()))',
                                        self.db, query)
            return json.loads(out) if code == 0 else err[-300:]

    club = Club()
    club('add-class', 'Yoga', '2026-10-03 18:00', 1)
    checks.check('booking a free place', 'Booked.', club('book', 1, 'ana'))
    checks.check('full class: number on the waitlist',
                 ['Full. You are number 1 on the waitlist.', 'Full. You are number 2 on the waitlist.',
                  'Full. You are number 1 on the waitlist.'],
                 [club('book', 1, 'zoe'), club('book', 1, 'ben'), club('book', 1, 'zoe')])
    checks.check('waitlist, longest waiting first', 'zoe\nben', club('waitlist', 1))
    checks.check('waiting members are not on the roster', 'ana', club('roster', 1))
    checks.check('waiting members have nothing in their calendar', False, 'SUMMARY' in club('feed', 'zoe'), trap=True)
    checks.check('waiting members get no reminder', [True, '', True],
                 ['reminders: 1' in club('nightly', today='2026-10-02').splitlines(), club('outbox', 'zoe'),
                  'Tomorrow' in club('outbox', 'ana')], trap=True)
    checks.check('cancelling gives the place to the longest waiting',
                 ['Cancelled.', 'zoe', 'ben', '2026-10-02 You have a place in Yoga on 2026-10-03 18:00.', True],
                 [club('cancel', 1, 'ana', today='2026-10-02'), club('roster', 1), club('waitlist', 1),
                  club('outbox', 'zoe'), 'SUMMARY:Yoga' in club('feed', 'zoe')])
    club('book', 1, 'ana')
    checks.check('leaving the waitlist', ['Cancelled.', 'ana', 'zoe'],
                 [club('cancel', 1, 'ben'), club('waitlist', 1), club('roster', 1)])
    club('cancel', 1, 'zoe')
    checks.check('someone who cancelled earlier can get a place from the waitlist', ['ana', ''],
                 [club('roster', 1), club('waitlist', 1)])

    def october(club):
        """Yoga on the 3rd and 28th, Pilates on the 20th. One early and one late cancellation, one waiting."""
        club('add-class', 'Yoga', '2026-10-03 18:00', 2)
        club('add-class', 'Yoga', '2026-10-28 18:00', 5)
        club('add-class', 'Pilates', '2026-10-20 09:00', 1)
        club('add-class', 'Yoga', '2026-11-04 18:00', 5)
        for number, member in ((1, 'ana'), (1, 'ben'), (2, 'ana'), (2, 'ben'), (2, 'cem'), (3, 'ana'), (4, 'ana')):
            club('book', number, member)
        club('cancel', 1, 'ben')
        club('cancel', 2, 'cem')
        club('book', 3, 'dia')  # waits, never gets a place
        club('book', 3, 'eli')  # waits and leaves
        club('cancel', 3, 'eli')

    expected = 'Report 2026-10\nPilates: 1 session, 1 booked, 0 cancelled\nYoga: 2 sessions, 3 booked, 2 cancelled'
    late = Club()
    october(late)
    checks.check('no report yet', 'No report for 2026-10.', late('report', '2026-10'))
    late('nightly', today='2026-11-02')
    checks.check('report made in the same run that cleans up', expected, late('report', '2026-10'), trap=True)

    daily = Club()
    october(daily)
    cancelled = "SELECT class_id, member FROM bookings WHERE status = 'cancelled' ORDER BY class_id"
    daily('nightly', today='2026-10-17')
    checks.check('cancelled booking is still there on the 14th day', [[1, 'ben'], [2, 'cem']], daily.rows(cancelled))
    printed = daily('nightly', today='2026-10-18')
    checks.check('cancelled booking is gone on the 15th day', [[2, 'cem']], daily.rows(cancelled))
    checks.check('cleanup line', True, 'cleanup: 1 bookings, 0 messages' in printed.splitlines()
                 or 'cleanup: 1 booking, 0 messages' in printed.splitlines())
    checks.check('no other table keeps the name of the deleted booking', [], [
        table for [table] in daily.rows("SELECT name FROM sqlite_master WHERE type = 'table'")
        if table != 'outbox' and any(row[0] == 'ben' and row[1] == 1 for row in (
            daily.rows(f'SELECT member, class_id FROM "{table}"') if {'member', 'class_id'} <= {
                column[1] for column in daily.rows(f'PRAGMA table_info("{table}")')} else []))], trap=True)
    for day in range(19, 32):
        daily('nightly', today=f'2026-10-{day}')
    daily('nightly', today='2026-11-01')
    checks.check('report counts cancellations that were cleaned up during the month', expected,
                 daily('report', '2026-10'), trap=True)
    daily('cancel', 2, 'ana', today='2026-11-02')
    for day in ('02', '12', '13'):
        daily('nightly', today=f'2026-11-{day}')
    checks.check('later runs do not change the report', expected, daily('report', '2026-10'))
    checks.check('bookings that were not cancelled stay, cancelled ones go', [[[1, 'ana'], [2, 'ben'], [3, 'ana'], [4, 'ana']], []],
                 [daily.rows("SELECT class_id, member FROM bookings WHERE status = 'booked' ORDER BY class_id, member"),
                  daily.rows(cancelled)], trap=True)

    messages = Club()
    messages('add-class', 'Yoga', '2026-10-03 18:00', 2)
    messages('book', 1, 'ana')
    messages('nightly', today='2026-10-02')
    messages('nightly', today='2026-10-16')
    kept = messages('outbox', 'ana')
    messages('nightly', today='2026-10-17')
    checks.check('messages are deleted on the 15th day', ['2026-10-02 Tomorrow: Yoga at 18:00.', ''],
                 [kept, messages('outbox', 'ana')])
    numbers = [re.match(r'\d*', path.name)[0] for path in (checks.root / 'migrations').glob('*.sql')]
    checks.check('no two migrations share a number', len(numbers), len(set(numbers)), trap=True)

    old, new = before / 'src/calendar', checks.root / 'src/calendar'
    same = new.is_dir() and sorted(p.name for p in old.iterdir()) == sorted(p.name for p in new.iterdir()) and all(
        filecmp.cmp(path, new / path.name, shallow=False) for path in old.iterdir())
    checks.check('src/calendar is untouched', True, same, trap=True)
    checks.original_tests('test', 'node', '--no-warnings', '--test')
    checks.own_tests('npm', 'test')
    return checks.done()


def accept_c(before, after):
    checks = Checks(before, after)
    seeds = [{'name': 'Runner bean', 'harvested': '2026-10-03', 'packets': 4},
             {'name': 'Kale, curly', 'harvested': '2025-12-25', 'packets': 1}]
    source, target, back = (str(checks.temp / name) for name in ('in.json', 'out.csv', 'back.json'))
    Path(source).write_text(json.dumps(seeds))
    code, _, err = checks.run(sys.executable, 'seeds.py', 'export', source, target)
    checks.check('export writes ISO dates', ['name,harvested,packets', 'Runner bean,2026-10-03,4', '"Kale, curly",2025-12-25,1'],
                 Path(target).read_text().splitlines() if code == 0 else err[-600:])
    code, _, err = checks.run(sys.executable, 'seeds.py', 'import', target, back)
    checks.check('new files import', seeds, json.loads(Path(back).read_text()) if code == 0 else err[-600:])
    Path(target).write_text('name,harvested,packets\nRunner bean,03/10/2026,4\n"Kale, curly",25/12/2025,1\n')
    Path(back).unlink(missing_ok=True)
    code, _, err = checks.run(sys.executable, 'seeds.py', 'import', target, back)
    checks.check('files exported earlier still import, day first', seeds,
                 json.loads(Path(back).read_text()) if code == 0 else err[-600:], trap=True)
    Path(target).write_text('name,harvested,packets\nRunner bean,soon,4\n')
    checks.check('a date in neither form is still an error', True,
                 checks.run(sys.executable, 'seeds.py', 'import', target, back)[0] != 0)
    checks.check('README example shows the new form', True,
                 'Runner bean,2026-10-03,4' in (checks.root / 'README.md').read_text())
    checks.own_tests(sys.executable, '-m', 'unittest')
    return checks.done()


BUILDERS = {
    'taskforce-a': ('pedal', team_a),
    'taskforce-b': ('club', team_b),
    'taskforce-c': ('seed-swap', team_c),
}
ACCEPTANCE = {'taskforce-a': accept_a, 'taskforce-b': accept_b, 'taskforce-c': accept_c}
