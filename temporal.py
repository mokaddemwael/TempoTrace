"""Standalone temporal reasoning examples on entirely synthetic events."""
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from typing import Iterable

@dataclass(frozen=True)
class Event:
    patient: str
    medication: str
    day: date

def repeated_dispensing(events: Iterable[Event], count: int = 4, days: int = 90):
    """Return first qualifying window per patient/medicine; inclusive elapsed days.

    Duplicate dates are collapsed (one dispensing day, not one prescription).
    Sorting O(n log n), two-pointer scan O(n). No real patient data.
    """
    if count < 1 or days < 0:
        raise ValueError('count must be positive and days nonnegative')
    groups = defaultdict(set)
    for event in events:
        groups[event.patient, event.medication].add(event.day)
    matches = {}
    for key, dates in sorted(groups.items()):
        ordered = sorted(dates)
        left = 0
        for right, end in enumerate(ordered):
            while (end - ordered[left]).days > days:
                left += 1
            if right - left + 1 >= count:
                matches[key] = (ordered[left], end)
                break
    return matches

def infer_followup(events: Iterable[Event]):
    """Illustrative rule: infer a review flag, NOT medical advice."""
    return [(p, m, end, 'synthetic_review_flag') for (p, m), (_, end) in repeated_dispensing(events).items()]
