from dataclasses import dataclass
from datetime import time


@dataclass(frozen=True)
class Event:
    person: str
    subject: str
    start: time
    end: time
