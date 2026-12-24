"""Parse the DPR elected-member determination (Decision 1206/2024), table text."""
import re
from dataclasses import dataclass, field

DISTRICT = re.compile(r"DAERAH\s+PEMILIHAN\s*:\s*(.+?)\s*$")
SEATS = re.compile(r"ALOKASI\s+KURSI\s*:\s*(\d+)")
MEMBER = re.compile(
    r"^\s*(\d{1,2})\.\s+(\S.*?)\s{2,}(\d{1,3}(?:[.,]\d{3})*)\s+(\d{1,2})\s+(Partai\s.+?)\s*$",
    re.IGNORECASE,
)
# A long name wraps above and below its row, leaving the row without one.
NAMELESS = re.compile(
    r"^\s*(\d{1,2})\.\s+(\d{1,3}(?:[.,]\d{3})*)\s+(\d{1,2})\s+(Partai\s.+?)\s*$",
    re.IGNORECASE,
)


@dataclass
class Member:
    order: int
    name: str
    votes: int
    list_number: int
    party_name: str


@dataclass
class District:
    name: str
    magnitude: int = None
    members: list = field(default_factory=list)


def _words(text):
    return " ".join(text.split())


def parse(text):
    districts, current = {}, None
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if match := DISTRICT.search(line):
            name = _words(match[1])
            current = districts.setdefault(name, District(name))
        elif current is None:
            continue
        elif match := SEATS.search(line):
            current.magnitude = int(match[1])
        elif match := MEMBER.match(line):
            current.members.append(Member(
                int(match[1]), match[2], int(re.sub(r"[.,]", "", match[3])),
                int(match[4]), _words(match[5]),
            ))
        elif (match := NAMELESS.match(line)) and 0 < index < len(lines) - 1:
            current.members.append(Member(
                int(match[1]), _words(f"{lines[index - 1]} {lines[index + 1]}"),
                int(re.sub(r"[.,]", "", match[2])), int(match[3]), _words(match[4]),
            ))
    return list(districts.values())
