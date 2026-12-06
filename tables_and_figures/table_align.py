r"""Line up the decimal points in the numeric columns of a LaTeX table.

The tables use centred columns. A centred cell such as $-$1.1 is wider than
9.3, and 14.7 is wider than 8.8, so their decimal points do not line up. This
module gives every number in a column the same width, which leaves the column
centred under its head and puts the decimal points in one vertical line.

Each number is split at the decimal point. The part to the left (sign or "(",
then the digits) is set flush right in a space as wide as the widest left part
in the column; the part to the right (decimals, then ")" or \%) is set flush
left in a space as wide as the widest right part. A minus sign can therefore
take the place of a tens digit, so a column holding 14.7 and $-$1.1 is no wider
than before. Widths come from the Latin Modern metrics (digits 0.5em, signs
0.778em, and so on) and are only used to pick the widest part; LaTeX measures
the actual space with \phantom.

A number is a cell of the form [$-$, + or "("] digits [, digits] [.digits]
[")" or \%], for example 9.3, $-$1.1, +0.4, 36,119, (0.263) or 12.5\%. Whole
numbers and numbers with different counts of decimal places are aligned
separately, so a count row above rows of RMSEs, or three-decimal coefficients
below them, keep their own centring and do not widen the column. Any other cell (text, dashes,
\textcolor{gray}{...}, ranges such as 2008--2024) is left as it is. Head rows,
above the first \midrule, are not touched.

Used by figuresHQ.ipynb (poq_table_style) and sensitivity_analyses/make_paper_outputs.py.
"""
import re

NUM = re.compile(r'^(?P<pre>\$-\$|\+|\()?(?P<int>\d[\d,]*)(?P<dec>\.\d+)?(?P<suf>\\%|\))?$')
ROW_END = re.compile(r'(\\\\(?:\[[^\]]*\])?)(\s*)$')
SPLIT = re.compile(r'(?<!\\)&')
MULTI = re.compile(r'^\s*\\multicolumn\{(\d+)\}')
EM = {'$-$': 0.778, '+': 0.778, '(': 0.389, ')': 0.389, '\\%': 0.833, ',': 0.278, '.': 0.278}


def _width(parts):
    return sum(EM.get(p, 0.5) for p in parts)


def _split(m):
    """Left and right parts of a matched number, as lists of glyph tokens."""
    left = ([m.group('pre')] if m.group('pre') else []) + list(m.group('int'))
    right = list(m.group('dec') or '') + ([m.group('suf')] if m.group('suf') else [])
    return left, right


def _cells(line):
    """Split a table row into (cells, row ending), or None if it is not a row."""
    if '&' not in line:
        return None
    m = ROW_END.search(line)
    if not m:
        return None
    return SPLIT.split(line[:m.start()]), line[m.start():]


def _columns(cells):
    """Yield (column index, cell) pairs, counting \\multicolumn spans."""
    col = 0
    for c in cells:
        yield col, c
        m = MULTI.match(c)
        col += int(m.group(1)) if m else 1


def align_decimals(lines, start=0, end=None):
    """Pad numeric cells in lines[start:end] so each column's decimals line up.

    Rows before the first \\midrule at or after `start` are head rows and are
    skipped. Returns a new list of lines.
    """
    lines = list(lines)
    end = len(lines) if end is None else end
    body = next((i for i in range(start, end) if lines[i].lstrip().startswith(r'\midrule')), None)
    if body is None:
        return lines

    # 1. Widest left and right part in each column, by number of decimal places.
    widest = {}
    for i in range(body, end):
        parsed = _cells(lines[i])
        if not parsed:
            continue
        for col, c in _columns(parsed[0]):
            m = NUM.match(c.strip())
            if not m:
                continue
            key = (col, len(m.group('dec') or ''))
            left, right = _split(m)
            w = widest.setdefault(key, {'n': 0, 'left': [], 'right': []})
            w['n'] += 1
            if _width(left) > _width(w['left']):
                w['left'] = left
            if _width(right) > _width(w['right']):
                w['right'] = right

    # 2. Rewrite each numeric cell as [left, flush right][right, flush left].
    for i in range(body, end):
        parsed = _cells(lines[i])
        if not parsed:
            continue
        cells, ending = parsed
        out = []
        for col, c in _columns(cells):
            m = NUM.match(c.strip())
            w = widest.get((col, len(m.group('dec') or ''))) if m else None
            if not w or w['n'] < 2:
                out.append(c)
                continue
            left, right = _split(m)
            text = ''
            if _width(left) == _width(w['left']):
                text += ''.join(left)
            else:
                text += r'\phantom{' + ''.join(w['left']) + r'}\llap{' + ''.join(left) + '}'
            if _width(right) == _width(w['right']):
                text += ''.join(right)
            else:
                text += (r'\rlap{' + ''.join(right) + '}' if right else '') + r'\phantom{' + ''.join(w['right']) + '}'
            lead = c[:len(c) - len(c.lstrip())]
            trail = c[len(c.rstrip()):]
            out.append(lead + text + trail)
        lines[i] = '&'.join(out) + ending
    return lines
