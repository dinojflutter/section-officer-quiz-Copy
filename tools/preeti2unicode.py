"""Convert Preeti-font Nepali text (as copied from old PSC PDFs) to Unicode Devanagari.

Usage:
  python tools/preeti2unicode.py input.txt > output.txt
  python tools/preeti2unicode.py --pdf paper.pdf > paper.txt     (needs: pip install pypdf)
  python tools/preeti2unicode.py --text "nf]s ;]jf cfof]u"

English runs inside the text (e.g. "(Administrative Aptitude Test)") are kept as they are when
they look like ordinary English words. Always proofread the output before adding questions.
"""
import re
import sys

COMBOS = [("cf}", "औ"), ("cf]", "ओ"), ("cf", "आ"), ("P]", "ऐ"), ("O{", "ई"), ("km", "फ"), ("qm", "क्र"), ("Qm", "क्त"),
          ("em", "झ"), ("Tm", "क्त"), ("´", "झ"), ("Rm", "च्र")]
MAP = {
    "a": "ब", "b": "द", "c": "अ", "d": "म", "e": "भ", "f": "ा", "g": "न", "h": "ज", "i": "ष्", "j": "व", "k": "प", "l": "ि",
    "n": "ल", "o": "य", "p": "उ", "q": "त्र", "r": "च", "s": "क", "t": "त", "u": "ग", "v": "ख", "w": "ध", "x": "ह", "y": "थ", "z": "श",
    "A": "ब्", "B": "द्य", "C": "ऋ", "D": "म्", "E": "भ्", "F": "ँ", "G": "न्", "H": "ज्", "I": "क्ष्", "J": "व्", "K": "प्", "L": "ी",
    "M": "ः", "N": "ल्", "O": "इ", "P": "ए", "Q": "त्त", "R": "च्", "S": "क्", "T": "त्", "U": "ग्", "V": "ख्", "W": "ध्", "X": "ह्",
    "Y": "थ्", "Z": "श्",
    "0": "ण्", "1": "ज्ञ", "2": "द्द", "3": "घ", "4": "द्ध", "5": "छ", "6": "ट", "7": "ठ", "8": "ड", "9": "ढ",
    "!": "१", "@": "२", "#": "३", "$": "४", "%": "५", "^": "६", "&": "७", "*": "८", "(": "९", ")": "०",
    "`": "ञ", "~": "ञ्", "-": "(", "_": ")", "=": ".", "+": "ं", "[": "ृ", "{": "\u0001", "]": "े", "}": "ै", "\\": "्", "|": "्र",
    ";": "स", ":": "स्", "'": "ु", '"': "ू", "<": "?", ".": "।", ">": "श्र", "/": "र", "?": "रु",
    "Ø": "्य", "Ì": "न्न", "Ë": "ङ्ग", "Í": "ङ्क", "Î": "ङ्ख", "å": "द्व", "§": "ट्ट", "Ý": "ट्ठ", "÷": "/", "Ö": "=", "Ù": ";",
}
CONS = "कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहक्षत्रज्ञ"
MATRA = "ािीुूृेैोौंँः"
ENGLISH = re.compile(r"\b(?:[A-Z][a-z]{2,}|[a-z]{4,})(?:[ \-][A-Za-z]{2,})*\b")
SAFE_ENGLISH = {"the", "and", "test", "examination", "system", "written", "stage", "paper", "general", "language", "english",
                "aptitude", "administrative", "awareness", "questions", "multiple", "choice", "objective", "subjective",
                "interview", "group", "practical", "service", "related", "subject", "level", "marks", "part", "unit"}


def convert_chunk(s):
    for a, b in COMBOS:
        s = s.replace(a, b)
    s = "".join(MAP.get(ch, ch) for ch in s)
    s = s.replace("्ा", "")                       # half form + ा = full letter (e.g. क्ष् + ा = क्ष)
    s = re.sub(r"ि((?:[%s]्)*[%s])" % (CONS, CONS), r"\1ि", s)   # move short-i after its consonant cluster
    # reph: marker typed after a syllable -> र् before the syllable's consonant cluster
    s = re.sub(r"((?:[%s]्)*[%s][%s]*)\u0001" % (CONS, CONS, MATRA), r"र्\1", s)
    s = s.replace("\u0001", "र्")
    for a, b in (("अा", "आ"), ("ाे", "ो"), ("ाै", "ौ"), ("आे", "ओ"), ("आै", "औ"), ("एे", "ऐ"), ("ेा", "ो"), ("ंु", "ुं"), ("ँु", "ुँ")):
        s = s.replace(a, b)
    return s


def convert(text):
    """Convert, but keep obvious English words (Latin words of ordinary shape) untouched."""
    out, pos = [], 0
    for m in ENGLISH.finditer(text):
        word = m.group(0)
        if word.split()[0].lower() in SAFE_ENGLISH or (word[0].isupper() and word[1:].islower() and len(word) > 4 and not re.search(r"[\[\]{}|;:']", word)):
            out.append(convert_chunk(text[pos:m.start()]))
            out.append(word)
            pos = m.end()
    out.append(convert_chunk(text[pos:]))
    return "".join(out)


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if args[0] == "--text":
        text = " ".join(args[1:])
    elif args[0] == "--pdf":
        from pypdf import PdfReader
        text = "\n".join(p.extract_text() or "" for p in PdfReader(args[1]).pages)
    else:
        text = open(args[0], encoding="utf-8", errors="replace").read()
    sys.stdout.reconfigure(encoding="utf-8")
    print(convert(text))


if __name__ == "__main__":
    main()
