"""Parse the DPR candidate annex (Decision 360/2024, Annex III) from layout text."""
import re
from dataclasses import dataclass, field

NUMBER = r"(\d{1,3}(?:[.,]\d{3})*)"  # the annex uses both separators
DISTRICT = re.compile(r"DAERAH PEMILIHAN\s*:\s*(.+?)\s*$")
# Every party name in the annex starts with "Partai"; some pages overprint the column header on it.
PARTY = re.compile(r"^\s{0,2}(\d{1,2})\.\s+(?i:Partai)\s+(.*)$")
TRAILING = re.compile(r"\s{2,}" + NUMBER + r"\s*$")
CANDIDATE = re.compile(r"^\s*(\d{1,2})[. ]\s*(\S.*?)\s{2,}" + NUMBER + r"(?:\s+[IVXL]+\*?)?\s*$")
ALONE = re.compile(r"^\s*" + NUMBER + r"\s*$")
COLUMNS = "NOMOR, NAMA PARTAI"
TOTAL = re.compile(r"TOTAL SUARA\s+" + NUMBER + r"(?![\d.,])")


@dataclass
class Candidate:
    number: int
    name: str
    votes: int


@dataclass
class Block:
    district: str
    party_number: int
    party_only: int = None
    candidates: list = field(default_factory=list)
    total: int = None


def _integer(text):
    return int(re.sub(r"[.,]", "", text))


def parse(text):
    blocks, district, current, columns_seen = [], None, None, False
    for line in text.splitlines():
        if match := DISTRICT.search(line):
            words = match[1].split()
            spaced = len(words) > 2 and all(len(w) == 1 for w in words)
            district = ("" if spaced else " ").join(words)
        elif match := PARTY.match(line):
            # An overprinted line ends in column labels, not votes.
            rest = match[2].removesuffix("PERINGKAT").rstrip()
            value = None if "SUARA" in rest else TRAILING.search(rest)
            current = Block(district, int(match[1]), _integer(value[1]) if value else None)
            columns_seen = False
            blocks.append(current)
        elif current is None:
            continue
        elif COLUMNS in line:
            columns_seen = True
        elif match := TOTAL.search(line):
            current.total = _integer(match[1])
            current = None
        elif match := CANDIDATE.match(line):
            current.candidates.append(Candidate(int(match[1]), match[2], _integer(match[3])))
        elif current.party_only is None and columns_seen and (match := ALONE.match(line)):
            current.party_only = _integer(match[1])
    return blocks


def check_block(block):
    """Problems with a parsed block. Source values are never altered."""
    problems = []
    numbers = [c.number for c in block.candidates]
    if numbers != list(range(1, len(numbers) + 1)):
        problems.append(f"candidate numbers {numbers} are not 1..{len(numbers)}")
    if block.total is None:
        return problems + ["no printed total"]
    if block.party_only is None:
        return problems + ["no party-only votes"]
    calculated = block.party_only + sum(c.votes for c in block.candidates)
    if calculated != block.total:
        problems.append(f"sum {calculated} != printed total {block.total}")
    return problems


def reconcile(blocks):
    """Return (blocks that add up, unresolved list).

    Repeated blocks for one district and party are accepted only if every one
    that adds up shows the same figures.
    """
    readings = {}
    for item in blocks:
        key = ("".join(item.district.split()), item.party_number)
        readings.setdefault(key, []).append(item)
    good, unresolved = [], []
    for (_, party), items in readings.items():
        district = items[0].district
        sound = [b for b in items if not check_block(b)]
        figures = {(b.party_only, b.total, tuple((c.number, c.votes) for c in b.candidates)) for b in sound}
        if len(figures) == 1:
            sound[0].district = district
            good.append(sound[0])
        else:
            problems = ["readings disagree"] if figures else check_block(items[0])
            unresolved.append((district, party, problems))
    return good, unresolved
