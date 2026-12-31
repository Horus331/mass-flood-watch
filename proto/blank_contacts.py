"""Blank e-mail addresses and phone numbers in public texts before they are saved in this public repository (31 Dec 2026).
Used by ms4_fetch.py (town stormwater reports to the EPA) and transfer_d456.py (city report texts). Works on plain text and on raw JSON text."""
import re
_S = r'(?:(?<=\\n)|(?<=\\t)|(?<![\w.%+/\\-]))'
EMAIL = re.compile(_S + r"[A-Za-z0-9][\w.%+'-]*\s?@\s?[A-Za-z0-9-]+(?:\s?\.\s?[A-Za-z0-9-]+)*\s?\.\s?(?:gov|us|com|org|net|edu|ma|info|biz|coop)\b(?!/)", re.I)
PHONE = re.compile(r'(?<![\w.$/#=-])(?:\+?1[ .-]?)?(?:\([2-9]\d{2}\)[\s-]?\s?|[2-9]\d{2}\s?[.\-–/ ]\s?)[2-9]\d{2}\s?[.\-–]\s?\d{4}(?![\d]|[.\-]\d)|\(?(?<!\d)[2-9]\d{2}\)\s?[2-9]\d{2}-\d{4}(?!\d)')
# the EPA form's contact line, where the PDF text came out broken: "Email: ~[xy- z@..  Phone Number: ~[(9_7_8_)_5.."
FORM = re.compile(r'(?i)(e-?mai[l1]\s?:)([^\n]*?)(\[?\s?[I|]?phone number\s?:?)([^\n]*)')
E_, P_ = '[email removed]', '[phone removed]'


def _form(m):
    e, p = m.group(2), m.group(4)
    if E_ not in e and re.search(r'[A-Za-z]{1}.*@', e): e = f' {E_} '
    if P_ not in p and len(re.findall(r'\d', p)) >= 6: p = f' {P_}'
    return m.group(1) + e + m.group(3) + p


def blank(s):
    return FORM.sub(_form, PHONE.sub(P_, EMAIL.sub(E_, s)))
