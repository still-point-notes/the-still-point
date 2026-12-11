# Builds the 72 three-letter names from Exodus 14:19-21 (Hebrew, letters only).
# Name n = letter n of verse 19 + letter n counted from the END of verse 20 + letter n of verse 21.
import json, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
d = json.load(open(sys.argv[1], encoding='utf-8'))
def clean(s):
    s = re.sub(r'<[^>]+>', '', s); s = re.sub(r'\{[^}]*\}', '', s)
    return ''.join(c for c in s if '\u05d0' <= c <= '\u05ea')
a, b, c = [clean(x) for x in d['versions'][0]['text']]
assert len(a) == len(b) == len(c) == 72
br = b[::-1]
for n in range(1, 73):
    s = a[n-1] + br[n-1] + c[n-1]
    print(n, s, ' '.join(unicodedata.name(ch).replace('HEBREW LETTER ', '').title() for ch in s))
