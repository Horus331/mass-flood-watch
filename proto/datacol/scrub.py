"""Take out what must not be stored: house numbers, phone numbers, e-mail addresses, plates, and 'Mr / Mrs X' style names. Route numbers, times, depths and rain amounts stay."""
import re
ST = r'(?:st|street|rd|road|ave|avenue|dr|drive|ln|lane|ct|court|cir|circle|way|blvd|ter|terrace|pl|place|hwy|highway|pike|park|pkwy|hill)'
def scrub(s):
    s = re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+', '[email]', s or ''); s = re.sub(r'\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b', '[phone]', s)
    s = re.sub(r'(?i)\b(?<!route )(?<!rt )(?<!rte )(?<!us )(?<!ma )(?<!i-)\d{1,5}[a-z]?(?:\s*-\s*\d{1,5})?\s+(?=(?:[NSEW]\.?\s+)?(?:[A-Z][\w\'.]+\s+){1,3}' + ST + r'\b)', '', s)
    s = re.sub(r'\b(?:Mr|Mrs|Ms|Dr|Officer|Sgt|Chief|Lt)\.?\s+[A-Z][a-z]+', '[name]', s); s = re.sub(r'(?i)\b(reg|plate|license)\b[^,.;]{0,12}\b[A-Z0-9]{5,8}\b', '[plate]', s)
    return re.sub(r'\s+', ' ', s).strip()
if __name__ == '__main__':
    for a, b in [('At 95 Higgins St water', 'At Higgins St water'), ('Route 9 closed at 512 PM', 'Route 9 closed at 512 PM'), ('call 508-555-1212', 'call [phone]'), ('12 inches of water on Main Street', '12 inches of water on Main Street'), ('1234 N Main Street flooded', 'N Main Street flooded'), ('Route 140 Park Street flooded', 'Route 140 Park Street flooded')]:
        r = scrub(a); print('ok ' if r == b else 'BAD', a, '->', r)
