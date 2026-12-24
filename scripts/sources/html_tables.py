"""Tables from an HTML page as grids of text, with merged cells repeated. Standard library only."""
import re
from html.parser import HTMLParser

SKIP = {"style", "script", "sup"}


class _Tables(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tables, self.stack, self.skip = [], [], 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in SKIP:
            self.skip += 1
        elif tag == "table":
            table = {"class": attrs.get("class") or "", "rows": []}
            self.tables.append(table)
            self.stack.append(table)
        elif self.stack and tag == "tr":
            self.stack[-1]["rows"].append([])
        elif self.stack and tag in ("td", "th") and self.stack[-1]["rows"]:
            span = lambda name: int(re.match(r"\d+", attrs.get(name) or "1")[0])
            self.stack[-1]["rows"][-1].append(["", span("colspan"), span("rowspan")])
        elif self.stack and tag in ("br", "p", "li"):
            self._text(" ")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag == "table" and self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if not self.skip:
            self._text(data)

    def _text(self, data):
        if self.stack and self.stack[-1]["rows"] and self.stack[-1]["rows"][-1]:
            self.stack[-1]["rows"][-1][-1][0] += data


def _grid(rows):
    grid, carry = [], {}
    for cells in rows:
        row, column, pending = [], 0, list(cells)
        while pending or any(c >= column for c in carry):
            if column in carry:
                text, left = carry[column]
                row.append(text)
                carry[column] = (text, left - 1)
                if left == 1:
                    del carry[column]
                column += 1
            elif pending:
                text, across, down = pending.pop(0)
                text = " ".join(text.split())
                for _ in range(across):
                    row.append(text)
                    if down > 1:
                        carry[column] = (text, down - 1)
                    column += 1
            else:
                row.append("")
                column += 1
        grid.append(row)
    return grid


def tables(html):
    parser = _Tables()
    parser.feed(html)
    return [{"class": t["class"], "rows": _grid(t["rows"])} for t in parser.tables]
