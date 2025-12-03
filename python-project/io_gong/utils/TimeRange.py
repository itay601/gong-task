from dataclasses import dataclass
from datetime import time, timedelta


@dataclass(frozen=True)
class TimeRange:
    start: time
    end: time

    def duration(self) -> timedelta:
        return (
            timedelta(hours=self.end.hour, minutes=self.end.minute)
            - timedelta(hours=self.start.hour, minutes=self.start.minute)
        )
