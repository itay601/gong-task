import csv
from datetime import time, timedelta ,datetime
from typing import List, Dict
from pathlib import Path

from .events import Event
from .TimeRange import TimeRange


class Calendar:
    WORK_START = time(7, 0)
    WORK_END = time(19, 0)

    def __init__(self, file_path: str = None):
        if file_path is None:
            file_path = Path(__file__).resolve().parents[2] / "resources" / "calendar.csv"
        self.file_path = file_path
        self.events_by_person = {}
        self._load_events()

    # ----------------------------------------------------------------------
    # CSV LOADING
    # ----------------------------------------------------------------------
    def _load_events(self):
        with self.file_path.open() as f:
            reader = csv.reader(f)
            for person, subject, start, end in reader:
                event = Event(
                    person=person.strip(),
                    subject=subject.strip(),
                    start=self._parse_time(start),
                    end=self._parse_time(end),
                )
                self.events_by_person.setdefault(event.person, []).append(event)

        # Ensure events are sorted
        for person in self.events_by_person:
            self.events_by_person[person].sort(key=lambda ev: ev.start)

    # ----------------------------------------------------------------------
    @staticmethod
    def _parse_time(t: str) -> time:
        h, m = map(int, t.split(":"))
        return time(hour=h, minute=m)

    # ----------------------------------------------------------------------
    # MAIN FEATURE: FIND AVAILABLE SLOTS
    # ----------------------------------------------------------------------
    def find_available_slots(self, person_list: List[str], duration: timedelta):
        busy = self._merge_busy_times(person_list)
        free = self._invert_to_free(busy)

        valid_slots = []
        for slot in free:
            slot_start = slot.start
            latest_start = (datetime.combine(datetime.today(), slot.end) -
                            duration).time()

            # If the slot cannot fit the meeting, skip
            if latest_start < slot_start:
                continue

            valid_slots.append((slot_start, latest_start))

        return valid_slots

    # ----------------------------------------------------------------------
    def _merge_busy_times(self, person_list: List[str]) -> List[TimeRange]:
        """Merge all events from all persons into a sorted, non-overlapping list."""
        all_events = []
        for p in person_list:
            all_events.extend(self.events_by_person.get(p, []))

        # Sort by start time
        all_events.sort(key=lambda e: e.start)

        merged: List[TimeRange] = []
        for ev in all_events:
            start, end = ev.start, ev.end

            if not merged:
                merged.append(TimeRange(start, end))
                continue

            last = merged[-1]

            # overlapping
            if start <= last.end:
                merged[-1] = TimeRange(last.start, max(last.end, end))
            else:
                merged.append(TimeRange(start, end))

        return merged

    # ----------------------------------------------------------------------
    def _invert_to_free(self, busy: List[TimeRange]) -> List[TimeRange]:
        """Convert busy intervals to free intervals inside working hours."""
        free = []
        current = self.WORK_START

        for b in busy:
            if current < b.start:
                free.append(TimeRange(current, b.start))
            current = max(current, b.end)

        if current < self.WORK_END:
            free.append(TimeRange(current, self.WORK_END))

        return free
