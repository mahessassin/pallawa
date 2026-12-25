# Penanda versi untuk berkas bersama (transliterasi.js, belajar.js, belajar.css, fitur.js):
# alamatnya diberi ?v=<sidik isi> agar browser tidak memakai salinan lama dari cache setelah berkas diperbarui.
import os, re, glob, hashlib

AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
BERKAS = ['transliterasi.js', 'belajar/belajar.js', 'belajar/belajar.css', 'dokumen/fitur.js']


def sidik(rel):
    p = os.path.join(AKAR, rel)
    return hashlib.sha1(open(p, 'rb').read()).hexdigest()[:8] if os.path.exists(p) else None


def pasang():
    v = {os.path.basename(b): sidik(b) for b in BERKAS}
    for h in glob.glob(os.path.join(AKAR, '**', '*.html'), recursive=True):
        if '/_alat/' in h:
            continue
        s = open(h, encoding='utf-8').read()
        baru = re.sub(r'((?:src|href)="[^"?]*?(transliterasi\.js|belajar\.js|belajar\.css|fitur\.js))(\?v=[0-9a-f]+)?"',
                      lambda m: f'{m.group(1)}?v={v[m.group(2)]}"' if v.get(m.group(2)) else m.group(0), s)
        if baru != s:
            open(h, 'w', encoding='utf-8').write(baru)


if __name__ == '__main__':
    pasang()
