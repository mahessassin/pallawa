# Penanda versi untuk berkas bersama (transliterasi.js, belajar.js, belajar.css, fitur.js) dan font di fonts/:
# alamatnya diberi ?v=<sidik isi> agar browser tidak memakai salinan lama dari cache setelah berkas diperbarui.
# VERSI di dokumen/sw.js juga diganti dengan sidik font + mesin, agar salinan offline Dokumen ikut diperbarui.
import os, re, glob, hashlib

AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
BERKAS = ['transliterasi.js', 'belajar/belajar.js', 'belajar/belajar.css', 'dokumen/fitur.js']


def sidik(rel):
    p = os.path.join(AKAR, rel)
    return hashlib.sha1(open(p, 'rb').read()).hexdigest()[:8] if os.path.exists(p) else None


def pasang():
    v = {os.path.basename(b): sidik(b) for b in BERKAS}
    font = {os.path.basename(p): sidik(os.path.relpath(p, AKAR)) for p in sorted(glob.glob(os.path.join(AKAR, 'fonts', '*.woff2')))}
    for h in glob.glob(os.path.join(AKAR, '**', '*.html'), recursive=True):
        if '/_alat/' in h:
            continue
        s = open(h, encoding='utf-8').read()
        baru = re.sub(r'((?:src|href)="[^"?]*?(transliterasi\.js|belajar\.js|belajar\.css|fitur\.js))(\?v=[0-9a-f]+)?"',
                      lambda m: f'{m.group(1)}?v={v[m.group(2)]}"' if v.get(m.group(2)) else m.group(0), s)
        # font milik repo ini saja (fonts/... atau ../fonts/...), bukan font dari folder aksara lain
        baru = re.sub(r'''(["'(])((?:\.\./)*fonts/([\w.-]+\.woff2))(\?v=[0-9a-f]+)?(?=["')])''',
                      lambda m: f'{m.group(1)}{m.group(2)}?v={font[m.group(3)]}' if font.get(m.group(3)) else m.group(0), baru)
        if baru != s:
            open(h, 'w', encoding='utf-8').write(baru)
    sw = os.path.join(AKAR, 'dokumen', 'sw.js')
    if os.path.exists(sw):
        isi = ''.join(font.values()) + ''.join(x or '' for x in v.values())
        tanda = hashlib.sha1(isi.encode()).hexdigest()[:8]
        s = open(sw, encoding='utf-8').read()
        baru = re.sub(r"const VERSI = '[^']*'", f"const VERSI = '{tanda}'", s)
        if baru != s:
            open(sw, 'w', encoding='utf-8').write(baru)


if __name__ == '__main__':
    pasang()
