"""Non-mutating lint for new Bengali prose. Explicitly protect exact literals.
Exit 0 clean, 1 findings, 2 usage/input error. Suspect danda requires review.
"""
import argparse, bisect, re, sys, unicodedata as ud
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Issue:
    code: str
    line: int
    column: int
    detail: str

DIGITS='0-9০-৯'
NUM=rf'[{DIGITS}]+(?:[,.][{DIGITS}]+)*'
RANGE=re.compile(rf'(?<![\w]){NUM}[ \t]*[\u2013\u2014\u2015][ \t]*{NUM}(?![\w])')
BANGLA=r'[\u0980-\u09ff]'

def check(text, protect=()):
    # Mask exact literals without shifting offsets; all occurrences are exempt.
    mask=[False]*len(text)
    for literal in protect:
        if not literal or literal not in text:
            raise ValueError(f'empty or absent protected literal: {literal!r}')
        start=0
        while (i:=text.find(literal,start))>=0:
            mask[i:i+len(literal)]=[True]*len(literal); start=i+1
    visible=''.join('\x00' if m and ch not in '\r\n' else ch for ch,m in zip(text,mask))
    starts=[0]+[i+1 for i,ch in enumerate(text) if ch=='\n']; issues=[]
    def emit(code,i,detail):
        n=bisect.bisect_right(starts,i); issues.append(Issue(code,n,i-starts[n-1]+1,detail))
    ranges={i for m in RANGE.finditer(visible) for i in range(m.start(),m.end()) if visible[i] in '\u2013\u2014\u2015'}
    for i,ch in enumerate(visible):
        if ch in '\u2013\u2014\u2015' and i not in ranges: emit('dash',i,f'U+{ord(ch):04X} punctuation')
        elif ch=='\u200b': emit('zero_width_space',i,'U+200B')
        elif ch=='\ufeff': emit('bom',i,'U+FEFF')
    for m in re.finditer(r'[^\x00\r\n]+',visible):
        if not ud.is_normalized('NFC',m.group()):
            normalized=ud.normalize('NFC',m.group()); n=next((i for i,(a,b) in enumerate(zip(m.group(),normalized)) if a!=b),0)
            emit('non_nfc',m.start()+n,'segment is not NFC; review canonical normalization')
    # Ignore zero-width contamination for digit detection, without mutating the input.
    for m in re.finditer(rf'[{DIGITS}]+(?:(?:[,.\u200b\ufeff])?[{DIGITS}]+)*',visible):
        if re.search('[0-9]',m.group()) and re.search('[০-৯]',m.group()): emit('mixed_digits',m.start(),'Bangla and ASCII digits in one numeric token')
    for m in re.finditer(r'[ \t]+(?=[।,])',visible): emit('space_before_punctuation',m.start(),'space before danda or comma')
    # Indentation and Markdown's two trailing spaces are structural, not prose.
    for m in re.finditer(r' {2,}',visible):
        a=m.start(); b=m.end(); line_start=visible.rfind('\n',0,a)+1
        if not visible[line_start:a].strip(): continue
        if b<len(visible) and visible[b] in '\r\n' and b-a==2: continue
        emit('double_space',a,'multiple spaces inside prose')
    # Heuristic: only pipe/I adjacent to Bangla; avoid obvious Markdown table rows.
    for i,line in enumerate(visible.split('\n')):
        if line.strip().startswith('|') and line.strip().endswith('|'): continue
        for m in re.finditer(r'[|I]',line):
            a=m.start(); left=line[:a].rstrip(); right=line[a+1:].lstrip()
            if re.search(BANGLA+'$',left) and (not right or re.match(BANGLA,right)):
                emit('suspect_danda',starts[i]+a,'possible ASCII substitute for danda; review, do not auto-replace')
    return sorted(issues,key=lambda v:(v.line,v.column,v.code))

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('file',type=Path); p.add_argument('--protect',action='append',default=[],metavar='EXACT_LITERAL',help='repeat for exact code, URL, quote, or unchanged span; all occurrences protected'); args=p.parse_args(argv)
    try: issues=check(args.file.read_bytes().decode('utf-8'),args.protect)
    except (OSError,UnicodeError,ValueError) as exc:
        print(f'ERROR: {exc}',file=sys.stderr); return 2
    for x in issues: print(f'{x.line}:{x.column}: {x.code}: {x.detail}')
    print(f'{len(issues)} finding(s)'); return int(bool(issues))
if __name__=='__main__': raise SystemExit(main())
