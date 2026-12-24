"""Read a PDF's text layer as table rows, using the position of each piece of text."""


def lines_from_fragments(fragments):
    """Fragments are (left, bottom, right, top, text). Wide gaps become two spaces."""
    rows = []
    for fragment in sorted(fragments, key=lambda f: -(f[1] + f[3])):
        centre, height = (fragment[1] + fragment[3]) / 2, fragment[3] - fragment[1]
        if rows and abs(rows[-1][0] - centre) <= height / 2:
            rows[-1][1].append(fragment)
        else:
            rows.append((centre, [fragment]))
    lines = []
    for _, cells in rows:
        cells.sort()
        line, edge = cells[0][4], cells[0][2]
        for left, bottom, right, top, text in cells[1:]:
            line += ("  " if left - edge > (top - bottom) / 2 else " ") + text
            edge = right
        lines.append(line)
    return lines


def page_fragments(page):
    textpage = page.get_textpage()
    for index in range(textpage.count_rects()):
        left, bottom, right, top = textpage.get_rect(index)
        text = " ".join(textpage.get_text_bounded(left, bottom, right, top).split())
        if text:
            yield left, bottom, right, top, text


def read(path):
    """Return (text, numbers of pages that have no usable text layer)."""
    import pypdfium2  # imported here so the unit tests need no third-party package

    document = pypdfium2.PdfDocument(str(path))
    lines, blank = [], []
    for number, page in enumerate(document, 1):
        rows = lines_from_fragments(page_fragments(page))
        if sum(len(r) for r in rows) < 40:
            blank.append(number)
        lines.extend(rows)
    return "\n".join(lines), blank
