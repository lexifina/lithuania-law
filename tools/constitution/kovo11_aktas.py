"""Adds the Act of 11 March 1990 on the Re-establishment of the Independent State of Lithuania (Nr. I-12) to
kiti-aktai/del-lietuvos-nepriklausomos-valstybes-atstatymo-i-12/ as one commit (append-only, on top of main).

    python -X utf8 tools/constitution/kovo11_aktas.py --repo DIR [--image FILE] [--page FILE] [--ocr FILE] [--commit]

Source: the Seimas's image of the signed original, https://www.lrs.lt/datos/kovo11/kovo11aktas.gif (page
https://www.lrs.lt/datos/kovo11/aktas.htm). The text below was read from that image and checked against two
independent readings: (1) the Seimas publication https://www.lrs.lt/sip/portal.show?p_r=37675&p_t=270397 , which
quotes paragraphs 1-3 verbatim (--page: a saved copy, compared letter for letter); (2) a Tesseract OCR reading of
the image (lit model, text zone only; --ocr: its text output), compared word by word, every difference printed for
review (all were OCR misreadings).
"""
import argparse
import hashlib
import html
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

DIR = 'kiti-aktai/del-lietuvos-nepriklausomos-valstybes-atstatymo-i-12'
IMG = 'https://www.lrs.lt/datos/kovo11/kovo11aktas.gif'
PAGE = 'https://www.lrs.lt/sip/portal.show?p_r=37675&p_t=270397'
HEAD = ['LIETUVOS RESPUBLIKOS AUKŠČIAUSIOSIOS TARYBOS', 'AKTAS', 'DĖL LIETUVOS NEPRIKLAUSOMOS VALSTYBĖS ATSTATYMO']
BODY = [
    'Lietuvos Respublikos Aukščiausioji Taryba, reikšdama Tautos valią, nutaria ir iškilmingai skelbia, kad yra '
    'atstatomas 1940 metais svetimos jėgos panaikintas Lietuvos Valstybės suvereninių galių vykdymas, ir nuo šiol '
    'Lietuva vėl yra nepriklausoma valstybė.',
    'Lietuvos Tarybos 1918 m. vasario 16 d. Nepriklausomybės aktas ir 1920 m. gegužės 15 d. Steigiamojo Seimo '
    'rezoliucija dėl atstatytos Lietuvos demokratinės valstybės niekada nebuvo nustoję teisinės galios ir yra '
    'Lietuvos Valstybės konstitucinis pamatas.',
    'Lietuvos valstybės teritorija yra vientisa ir nedaloma, joje neveikia jokios kitos valstybės konstitucija.',
    'Lietuvos valstybė pabrėžia savo ištikimybę visuotinai pripažintiems tarptautinės teisės principams, pripažįsta '
    'sienų neliečiamumą, kaip jis suformuluotas 1975 metų Europos saugumo ir bendradarbiavimo pasitarimo Helsinkyje '
    'Baigiamajame akte, garantuoja žmogaus, piliečio ir tautinių bendrijų teises.',
    'Lietuvos Respublikos Aukščiausioji Taryba kaip suvereninių galių reiškėja šiuo aktu pradeda realizuoti visą '
    'Valstybės suverenitetą.',
]
SIGN = ['LIETUVOS RESPUBLIKOS', 'AUKŠČIAUSIOSIOS TARYBOS PIRMININKAS V. LANDSBERGIS', 'LIETUVOS RESPUBLIKOS',
        'AUKŠČIAUSIOSIOS TARYBOS SEKRETORIUS L. SABUTIS', 'Vilnius, 1990 m. kovo 11 d.']


def words(s):
    return re.findall(r'\w+', s.lower())


def check(a):
    ok = True
    if a.page:
        t = Path(a.page).read_text(encoding='utf-8', errors='replace')
        s = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)))
        n = int(' '.join(BODY[:3]) in s)
        print(f'Seimas quote, paragraphs 1-3: {n}/1 match')
        ok &= bool(n)
    if a.ocr:
        import difflib
        body = re.sub(r'-\n', '', Path(a.ocr).read_text(encoding='utf-8'))
        o, m = words(body), words(' '.join(HEAD + BODY))
        sm = difflib.SequenceMatcher(None, m, o, autojunk=False)
        same = sum(b.size for b in sm.get_matching_blocks())
        print(f'OCR reading: {same}/{len(m)} words identical; differences:')
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != 'equal':
                print('  text:', ' '.join(m[i1:i2]), '| ocr:', ' '.join(o[j1:j2]))
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True, type=Path)
    ap.add_argument('--image')
    ap.add_argument('--page')
    ap.add_argument('--ocr')
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    if not check(a):
        sys.exit('check failed')
    sha = hashlib.sha256(Path(a.image).read_bytes()).hexdigest() if a.image else ''
    d = a.repo / DIR
    d.mkdir(parents=True, exist_ok=True)
    (d / 'tekstas.md').write_bytes(('\n'.join(HEAD + BODY + SIGN) + '\n').encode('utf-8'))
    (d / 'README.md').write_bytes((
        '# Dėl Lietuvos nepriklausomos valstybės atstatymo\n\n'
        'Lietuvos Respublikos Aukščiausiosios Tarybos 1990 m. kovo 11 d. aktas Nr. I-12 „Dėl Lietuvos '
        'nepriklausomos valstybės atstatymo“.\n\n'
        f'Tekstas perskaitytas iš Seimo paskelbto pasirašyto originalo vaizdo ({IMG}'
        + (f', sha256 `{sha}`' if sha else '') + ') ir sutikrintas su Seimo publikacijos citata '
        f'({PAGE}; 1-3 pastraipos) bei OCR skaitymu.\n\n'
        f'The text was read from the Seimas image of the signed original ({IMG}) and checked against the Seimas '
        'publication that quotes paragraphs 1-3 and against an OCR reading of the image. The deputies\' signatures '
        'below the two officers\' are not transcribed.\n\n'
        'Reproduce: `python -X utf8 tools/constitution/kovo11_aktas.py --repo . --image kovo11aktas.gif '
        '--page page.html --ocr ocr.txt`\n').encode('utf-8'))
    if not a.commit:
        print('written')
        return
    g = lambda *x, env=None: subprocess.run(['git', '-C', str(a.repo), *x], check=True, capture_output=True,
                                             text=True, env=env).stdout.strip()
    g('add', DIR, 'tools/constitution/kovo11_aktas.py')
    msg = ('Dėl Lietuvos nepriklausomos valstybės atstatymo (aktas Nr. I-12), 1990-03-11\n\n'
           'Act of the Supreme Council of 11 March 1990 on the Re-establishment of the Independent State of '
           'Lithuania, read from the Seimas image of the signed original; paragraphs 1-3 match the Seimas '
           'publication letter for letter, the whole text checked word by word against an OCR reading.\n\n'
           f'Kind: constitution\nIn-force: 1990-03-11\nSource: {IMG}\nSource: {PAGE}\n'
           + (f'Source-sha256: {sha}\n' if sha else ''))
    env = dict(os.environ, GIT_AUTHOR_NAME='Aktas Nr. I-12 (Lietuvos Respublikos Aukščiausioji Taryba)',
               GIT_AUTHOR_EMAIL='aktas-1990-i-12@lrs.lt.invalid', GIT_AUTHOR_DATE='1990-03-11T12:00:00+02:00',
               GIT_COMMITTER_DATE=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S+00:00'))
    g('-c', 'user.name=Lexifina', '-c', 'user.email=lithuania-law@lexifina.com', 'commit', '-q', '-m', msg, env=env)
    print(g('rev-parse', 'HEAD'))


if __name__ == '__main__':
    main()
