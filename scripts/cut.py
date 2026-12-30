#!/usr/bin/env python3
"""source/*.txt (decoded Gita Press text) -> TeX/<skandha>/<...>-adhyaya-NN.tex, one file per adhyāya.

    python3 scripts/cut.py            # writes TeX/, skandhas.tex and REPORT.md

The words are not changed. What is done:
  * the Hindi heading under each "अथ …ऽध्यायः" (one or two lines), the sub-headings मङ्गलाचरण and कथाप्रारम्भ, and the footnote
    star are left out; every line left out is listed in REPORT.md;
  * the print sets a long-metre verse one pāda to a line, and the longest metres on eight half-pāda lines; those eight are joined
    into four. A pāda keeps the print's hyphen where a word runs over the break;
  * a daṇḍa misplaced at the end of an odd pāda is dropped (REPORT.md);
  * prose (skandha 5, and parts of 4-29, 6-9, 6-16, 6-19, 12-6) is \\gadyam{…}: its lines are joined, its own daṇḍas kept;
  * the few slips in scripts/fixes.tsv.
At the end every letter of the source is accounted for: either it is in TeX/ or it is in a line REPORT.md lists.
TeX/ is overwritten: once proofreading starts in TeX/, do not re-run.
"""
import re, collections, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
D = str.maketrans('०१२३४५६७८९', '0123456789')
MACRO = {1: 'onelineshloka', 2: 'twolineshloka', 3: 'threelineshloka', 4: 'fourlineindentedshloka', 6: 'sixlineindentedshloka'}
SPEAKER = re.compile(r'(उवाच|ुवाच|ूचुः|ऊचुः|ोवाच|ूचतुः)$')
SKANDHA = ['प्रथमः', 'द्वितीयः', 'तृतीय', 'चतुर्थः', 'पञ्चमः', 'षष्ठः', 'सप्तमः', 'अष्टमः', 'नवमः', 'दशमः', 'एकादशः', 'द्वादशः']
COUNT = {1: 19, 2: 10, 3: 33, 4: 31, 5: 26, 6: 19, 7: 15, 8: 24, 9: 24, 10: 90, 11: 31, 12: 13}   # adhyāyas; plus 6 and 4 in the Māhātmyas
SUBHEAD = {'मङ्गलाचरण', 'कथाप्रारम्भ', '*', 'श्रीमद्भागवतमहापुराणम्', '(पूर्वार्धः)', '(उत्तरार्धः)'}


def read():
    fix = collections.defaultdict(list)
    for l in open(ROOT / 'scripts/fixes.tsv', encoding='utf8'):
        if l[0] != '#': f, n, a, b, _ = l.rstrip('\n').split('\t'); fix[int(f), int(n)].append((a, b))
    out = []
    for f, name in ((1, 'bhagavatam-1-8'), (2, 'bhagavatam-9-12')):
        for n, l in enumerate(open(ROOT / f'source/{name}-mulam.txt', encoding='utf8'), 1):
            for a, b in fix.pop((f, n), []): assert l.count(a) == 1, (f, n, a, l); l = l.replace(a, b)
            l = re.sub(r'\s+', ' ', l).strip()
            out.append((f, n, re.sub(r'॥ (?=[०-९])', '॥', re.sub(r' +(?=[।॥])', '', l))))
    assert not fix, fix
    return out


def join(ls):
    s = ''
    for x in ls:
        x = x.strip()
        s = s[:-1] + x if s.endswith('-') else (s + ' ' + x if s else x)
    return s


def heading(l):
    h = re.sub('^अथ ', '', l)
    return h if h != l else {'अथा': 'अ', 'अथै': 'ए'}[l[:3]] + l[3:]


class Book:
    def __init__(s): s.files, s.cur, s.rep, s.drop, s.src = [], None, [], [], []


def main():
    L = read(); drop, rep, stats = [], [], collections.Counter(); files = []; cur = None; k = None; adh = 0; buf = []; half = []; extra = []
    first = None; i = 0; exp = 1; vid = ''

    def out(x): cur['t'].append(x + '\n')

    def verse(n, prose):
        nonlocal buf
        b = [re.sub(r'।$', '', x) if not prose else x for x in buf]; raw = buf; buf = []; tag = f"{k}-{adh}-{n}"
        if prose and len(raw) == 2 and raw[0].endswith('।'): prose = False; b = [raw[0][:-1], raw[1]]
        if prose: out(f'\\gadyam{{{join(raw)}}} %{tag}'); stats['prose'] += 1; return
        if raw[0].endswith('—') or raw[0].startswith(('ॐ नमो', '“ॐ नमो')):
            out(raw[0] + ('\\nopagebreak' if raw[0].endswith('—') else '')); raw, b = raw[1:], b[1:]
        dn = [x.endswith('।') for x in raw]
        if len(b) == 3 and dn[:2] == [False, True] and '-' not in raw[0][-1:] and tag == '5-20-44': b = [join(b[:2]), b[2]]
        elif len(b) == 8: b = [join(b[j:j + 2]) for j in range(0, 8, 2)]; stats['eight half-pādas joined'] += 1
        elif len(b) == 4 and dn != [False, True, False, False] or len(b) == 3 and dn != [True, True, False] or len(b) == 2 and dn != [True, False]:
            rep.append(f'- {tag}: daṇḍas not where the metre has them: ' + ' / '.join(raw))
        if len(b) == 1: half.append(tag)
        if len(b) not in MACRO: rep.append(f'- {tag}: {len(b)} lines'); raise SystemExit((tag, b))
        out(f'\\{MACRO[len(b)]}\n' + '\n'.join(f'{{{x}}}' for x in b) + f' %{tag}'); stats[len(b)] += 1

    while i < len(L):
        f, n, l = L[i]; i += 1
        if not l: continue
        m = re.fullmatch(r'(\S+) स्कन्धः', l)
        if m and m[1] in SKANDHA: k = SKANDHA.index(m[1]) + 1; cur = None; drop.append((f, n, l)); continue
        if l == 'श्रीमद्भागवतमाहात्म्यम्': k = 'M1' if f == 1 else 'M2'; cur = None; adh = 0; drop.append((f, n, l)); continue
        if re.fullmatch(r'अथ.*ध्यायः', l):
            assert not buf, (f, n, buf)
            new = not files or files[-1]['k'] != k; adh = 1 if new else adh + 1; exp = 1
            cur = dict(k=k, a=adh, t=[], n=0, head=heading(l)); files.append(cur); out(f'\\sect{{{cur["head"]}}}')
            drop.append((f, n, l)); drop.append(L[i]); i += 1
            if '॥' not in L[i][2] and '।' not in L[i][2] and not L[i][2].startswith('ॐ') and not SPEAKER.search(L[i][2]) and SPEAKER.search(L[i + 1][2]): drop.append(L[i]); i += 1
            for x in extra: out(x)
            extra = []
            continue
        if re.match('इति ?श्री', l) and ('महापुराणे' in l or 'पद्मपुराणे' in l or 'स्कान्दे' in l):
            assert not buf, (f, n, buf); c = [l]
            while not re.search(r'॥[०-९]+॥$', c[-1]): c.append(L[i][2]); i += 1; assert len(c) < 6, c
            c = join(c); out(c); num = int(re.search(r'॥([०-९]+)॥$', c)[1].translate(D)); cur['col'] = 1
            if num != adh: rep.append(f'- {k}-{adh}: the colophon says {num}')
            continue
        if l in SUBHEAD or l == '[अस्यार्थः]' and False: drop.append((f, n, l)); continue
        if cur and not cur.get('col') and SPEAKER.search(l) and len(l) < 40 and '॥' not in l and '।' not in l:
            if buf and buf[0].startswith('ॐ नमो') and len(buf) == 1: out(buf[0]); buf = []
            if buf:
                rep.append(f'- {k}-{adh}-{exp}: the speaker changes inside the verse, after: ' + ' / '.join(buf))
                for x in buf: out('\\onelineshloka*\n{' + x.rstrip('।') + '}')
                buf = []; cur['split'] = exp
            sp = re.sub(r'(?<=\S)(?<! )(उवाच|ऊचुः)$', r' \1', l); 
            if sp != l: rep.append(f'- {k}-{adh}-{exp}: speaker line spaced: {l}')
            out(f'\\uvacha{{{sp}}}'); continue
        if cur is None or cur.get('col'):
            if re.match('॥? ?इत.*(स्कन्धः समाप्तः|स्कन्धोत्तरार्धः सम्पूर्णः)', l) or l in ('सम्पूर्णोऽयं ग्रन्थः', '॥समाप्तमिदं श्रीमद्भागवतमाहात्म्यम्॥', '॥ समाप्तमिदं श्रीमद्भागवतमाहात्म्यम्॥', '॥ श्रीकृष्णार्पणमस्तु॥'): cur = files[-1]; out(l); continue
            if l.startswith('त्वदीयं वस्तु'): cur = files[-1]; out('\\twolineshloka*\n{' + l[:-1] + '}\n{' + L[i][2][:-1] + '}'); i += 1; continue
            if l.startswith('कृष्णं नारायणं वन्दे'): extra = ['\\twolineshloka*\n{' + l[:-1] + '}\n{' + L[i][2][:-1] + '}']; i += 1; continue
            drop.append((f, n, l)); continue
        p = 0
        for m in re.finditer(r'॥([०-९]+)(॥?)', l):
            x = l[p:m.start()].strip(); p = m.end()
            if x: buf.append(x)
            q = int(m[1].translate(D))
            if q != exp: rep.append(f'- {k}-{adh}-{exp}: the print has the number {q}')
            verse(exp, bool(m[2])); cur['n'] = exp; exp += 1
        x = l[p:].strip()
        if x: buf.append(x)
    assert not buf
    n = collections.Counter(x['k'] for x in files); assert {a: b for a, b in n.items() if isinstance(a, int)} == COUNT and n['M1'] == 6 and n['M2'] == 4, n
    assert all(x.get('col') for x in files)
    if (ROOT / 'TeX').exists(): shutil.rmtree(ROOT / 'TeX')
    main_, last = [], None; tot = collections.OrderedDict()
    for x in files:
        d, s, name = {'M1': ('00-Mahatmya-Padma', 'mahatmya-padma', 'श्रीमद्भागवतमाहात्म्यम् (पाद्मे)'), 'M2': ('13-Mahatmya-Skanda', 'mahatmya-skanda', 'श्रीमद्भागवतमाहात्म्यम् (स्कान्दे)')}.get(x['k']) or \
            (f"{x['k']:02d}-Skandha", f"skandha-{x['k']:02d}", {3: 'तृतीयः'}.get(x['k'], SKANDHA[x['k'] - 1]) + ' स्कन्धः' + ('' if x['k'] != 10 else ' (पूर्वार्धः)' if x['a'] < 50 else ' (उत्तरार्धः)'))
        if name != last: main_.append(f'\n\\chapt{{{name}}}'); last = name
        p = f"TeX/{d}/{s}-adhyaya-{x['a']:02d}"; (ROOT / p).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / (p + '.tex')).write_text('\n'.join(x['t']), encoding='utf8'); main_.append(f'\\input{{{p}}}'); t = tot.setdefault(d, [0, 0]); t[0] += 1; t[1] += x['n']
    (ROOT / 'skandhas.tex').write_text('\n'.join(main_).lstrip() + '\n', encoding='utf8')
    # every letter accounted for
    let = lambda s: re.sub(r'[^ऀ-ॣ]', '', s)
    a = collections.Counter(let(''.join(l for _, _, l in L)))
    tex = ''.join(re.sub(r'%\S+$|\\[a-z]+\*?', '', y, flags=re.M) for x in files for y in x['t'][1:])
    b = collections.Counter(let(tex + ''.join(l for _, _, l in drop)))
    diff = {c: a[c] - b[c] for c in set(a) | set(b) if a[c] != b[c]}
    assert not diff, diff
    (ROOT / 'REPORT.md').write_text('# What scripts/cut.py did and could not settle\n\n| Part | Adhyāyas | Numbered verses and prose passages |\n|---|---|---|\n' + ''.join(f'| {d} | {v[0]} | {v[1]} |\n' for d, v in tot.items())
        + f'\nThe letters of the source and of `TeX/` plus the lines left out are the same, counted one by one.\n\n## To look at\n\n' + '\n'.join(rep) + '\n\nVerses of a single half: ' + ', '.join(half)
        + '.\n\n## Lines of the source left out\n\n(file:line, 1 = bhagavatam-1-8, 2 = bhagavatam-9-12)\n\n' + '\n'.join(f'- {f}:{n} {l}' for f, n, l in drop) + '\n', encoding='utf8')
    print(tot, dict(stats), 'report', len(rep), 'dropped', len(drop))


main()
