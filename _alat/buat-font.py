# Membuat font "Yupa": huruf Pallawa yang ditaruh pada kode Unicode Kawi (U+11F00–U+11F5F).
# Pallawa belum ada di Unicode; Kawi adalah turunannya dengan struktur yang sama (huruf, tanda vokal,
# virama, penyambung pasangan), jadi teks dari situs ini tetap terbaca sebagai aksara Kawi di tempat lain.
# Bentuk huruf digambar ulang dengan goresan bulat, mengacu pada bentuk baku prasasti abad ke-7
# (tabel dalam proposal awal Unicode Pallava, Pandey 2018, L2/18-083) dan daftar huruf Bühler (1892).
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, psMat

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 64           # tebal goresan
SKALA_SUB = 0.62     # ukuran pasangan (konsonan di bawah)
TINGGI = 460         # tinggi badan huruf
SISI = 55            # jarak kiri dan kanan huruf

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'Yupa-Regular', 'Yupa', 'Yupa Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.1'
f.em = 1000
f.ascent, f.descent = 900, 300
f.os2_winascent, f.os2_windescent = 1000, 600
f.hhea_ascent, f.hhea_descent = 1000, -600
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 900, -300, 0

SKRIP = (('DFLT', ('dflt',)), ('kawi', ('dflt',)))


def gambar(g, jalur, tebal=TEBAL, matriks=None, titik_=()):
    """jalur: daftar goresan; titik (x, y) = garis lurus, ('c', x1, y1, x2, y2, x, y) = kurva kubik.
    titik_: daftar (x, y, r) untuk bulatan terisi. matriks: (skala, dx, dy) untuk pasangan."""
    s, dx, dy = matriks or (1, 0, 0)
    T = lambda x, y: (x * s + dx, y * s + dy)
    lapis = fontforge.layer()
    for gores in jalur:
        c = fontforge.contour()
        c.moveTo(*T(*gores[0]))
        for t in gores[1:]:
            if t[0] == 'c': c.cubicTo(T(t[1], t[2]), T(t[3], t[4]), T(t[5], t[6]))
            else: c.lineTo(*T(*t))
        lapis += c
    lapis = lapis.stroke('circular', tebal, 'round', 'round')
    for x, y, r in titik_:
        x, y = T(x, y); r *= s
        k = r * 0.5523
        c = fontforge.contour()
        c.moveTo(x, y + r)
        c.cubicTo((x + k, y + r), (x + r, y + k), (x + r, y)); c.cubicTo((x + r, y - k), (x + k, y - r), (x, y - r))
        c.cubicTo((x - k, y - r), (x - r, y - k), (x - r, y)); c.cubicTo((x - r, y + k), (x - k, y + r), (x, y + r))
        c.closed = True
        lapis += c
    g.layers['Fore'] = g.layers['Fore'] + lapis
    g.removeOverlap()


def C(x1, y1, x2, y2, x, y):
    return ('c', x1, y1, x2, y2, x, y)


def cincin(cx, cy, rx, ry=None):
    """Lingkaran/elips sebagai goresan tertutup."""
    ry = ry or rx; k = 0.5523
    return [(cx, cy + ry), C(cx + rx * k, cy + ry, cx + rx, cy + ry * k, cx + rx, cy), C(cx + rx, cy - ry * k, cx + rx * k, cy - ry, cx, cy - ry),
            C(cx - rx * k, cy - ry, cx - rx, cy - ry * k, cx - rx, cy), C(cx - rx, cy + ry * k, cx - rx * k, cy + ry, cx, cy + ry)]


# ---------------- Konsonan (kode Kawi) ----------------
# Badan huruf y 0–460; huruf tinggi naik sampai 790 dan turun sampai -150.
TURUN_U = lambda x: [(x, 300), (x, -80), C(x, -170, x + 105, -170, x + 105, -80), (x + 105, 60)]   # batang turun berujung U sempit

KONS = {
    'ka':  (0x11F12, [[(300, 790), (300, 470)], [(225, 700), (375, 700)],
                      [(150, 250), C(140, 420, 230, 470, 310, 470), C(430, 470, 480, 400, 470, 330), C(460, 270, 400, 240, 320, 255)],
                      TURUN_U(290)]),
    'kha': (0x11F13, [[(230, 320), C(140, 340, 140, 460, 230, 460), C(300, 460, 320, 400, 290, 340), C(200, 250, 110, 190, 130, 90),
                       C(150, 0, 260, -5, 330, 0), C(450, 10, 520, 80, 500, 190), C(485, 280, 400, 310, 350, 260), C(310, 220, 330, 160, 380, 150)]]),
    'ga':  (0x11F14, [[(100, 40), C(80, 260, 170, 430, 310, 430), C(450, 430, 540, 260, 520, 40)], [(255, 560), (305, 430)]]),
    'gha': (0x11F15, [[(70, 300), C(70, 440, 200, 450, 210, 330), (210, 90), C(210, 20, 260, 0, 330, 0), (470, 0), C(540, 0, 560, 40, 560, 100), (560, 440)],
                      [(385, 440), (385, 10)]]),
    'nga': (0x11F16, [[(480, 380), C(480, 440, 450, 460, 390, 460), (200, 460), C(110, 460, 80, 390, 140, 300), C(70, 230, 80, 0, 200, 0), (400, 0), C(450, 0, 480, 30, 480, 80)],
                      [(150, 270), (390, 250)]]),
    'ca':  (0x11F17, [[(110, 230), C(90, 50, 210, 0, 300, 0), C(400, 0, 510, 50, 490, 230), (110, 230)], [(160, 230), (290, 450), (320, 330)], [(420, 230), (440, 380)]]),
    'cha': (0x11F18, [cincin(370, 150, 140, 150), [(100, 40), C(100, 260, 200, 330, 270, 290)], [(200, 460), (250, 360)]]),
    'ja':  (0x11F19, [[(500, 380), C(500, 440, 470, 460, 410, 460), (200, 460), C(110, 460, 80, 390, 140, 300), C(70, 230, 80, 0, 200, 0), (420, 0), C(470, 0, 500, 30, 500, 80)],
                      [(150, 270), (480, 250)], [(330, 260), (330, 380)]]),
    'jha': (0x11F1A, [[(160, 600), C(200, 600, 230, 580, 230, 540), (230, -80), C(230, -170, 335, -170, 335, -80), (335, 60)],
                      [(450, 560), (450, 330), C(450, 240, 380, 210, 300, 215), (240, 235)]]),
    'ña':  (0x11F1B, [[(120, 520), C(80, 660, 240, 690, 270, 560), (270, -80), C(270, -170, 375, -170, 375, -80), (375, 100)],
                      [(340, 440), C(350, 520, 470, 520, 470, 430), (470, 250)]]),
    'ṭa':  (0x11F1C, [[(110, 180), C(90, 20, 220, 0, 300, 0), C(420, 0, 500, 60, 490, 180), C(480, 300, 360, 330, 270, 300),
                       C(190, 330, 220, 460, 320, 450)], [(390, 450), (430, 390)]]),
    'ṭha': (0x11F1D, [cincin(300, 165, 200, 165), [(230, 330), C(200, 400, 240, 460, 320, 450)], [(380, 450), (420, 390)]]),
    'ḍa':  (0x11F1E, [[(480, 50), C(400, -10, 160, -10, 110, 90), C(60, 190, 150, 270, 260, 280), C(180, 330, 200, 450, 300, 450), C(360, 450, 400, 420, 420, 380)]]),
    'ḍha': (0x11F1F, [[(480, 40), C(400, -10, 160, -10, 110, 90), C(60, 190, 150, 270, 260, 280), C(180, 330, 200, 450, 300, 450), C(360, 450, 400, 420, 420, 380)],
                      [(480, 40), C(520, 120, 470, 230, 330, 270)]]),
    'ṇa':  (0x11F20, [[(110, 400), C(110, 470, 230, 470, 250, 380)], [(490, 400), C(490, 470, 370, 470, 350, 380)], [(250, 380), (350, 380)],
                      [(300, 380), (300, 60)], [(130, 30), C(200, 60, 400, 60, 470, 30)]]),
    'ta':  (0x11F21, [[(90, 20), C(80, 220, 170, 330, 300, 330), C(430, 330, 520, 220, 510, 20)], [(300, 330), (300, 20)],
                      [(250, 470), C(290, 470, 300, 440, 300, 400), (300, 330)]]),
    'tha': (0x11F22, [cincin(300, 180, 200, 180), [(100, 180), (500, 180)], [(300, 360), (300, 460)]]),
    'da':  (0x11F23, [[(120, 400), C(140, 470, 260, 470, 260, 390), C(250, 320, 100, 210, 110, 100), C(120, 10, 300, -10, 470, 40), (510, 10)]]),
    'dha': (0x11F24, [[(100, 30), (500, 30), C(520, 230, 420, 360, 300, 360), C(180, 360, 80, 230, 100, 30)], [(300, 360), (300, 460)]]),
    'na':  (0x11F25, [[(300, 460), (300, 220)], [(210, 400), (390, 420)],
                      [(300, 220), C(220, 140, 130, 90, 150, 20)], [(300, 220), C(380, 120, 460, 40, 510, 40)]]),
    'pa':  (0x11F26, [[(100, 350), C(100, 450, 200, 460, 220, 380), C(230, 300, 140, 250, 130, 150), C(120, 40, 230, 0, 310, 0),
                       C(420, 0, 500, 60, 500, 200), (500, 460)]]),
    'pha': (0x11F27, [[(100, 350), C(100, 450, 200, 460, 220, 380), C(230, 300, 140, 250, 130, 150), C(120, 40, 230, 0, 310, 0),
                       C(420, 0, 500, 60, 500, 200), (500, 460)], [(500, 300), C(400, 330, 340, 250, 380, 190)]]),
    'ba':  (0x11F28, [[(240, 440), (160, 440), C(100, 440, 80, 400, 80, 340), (80, 100), C(80, 30, 130, 0, 200, 0), (420, 0),
                       C(490, 0, 520, 30, 520, 100), (520, 340), C(520, 410, 490, 440, 420, 440), (330, 440), (300, 370)]]),
    'bha': (0x11F29, [[(260, 460), C(200, 460, 160, 420, 170, 360), C(260, 300, 450, 330, 480, 200), (480, 60), C(480, 0, 440, -10, 400, 20)],
                      [(170, 360), C(100, 280, 80, 120, 120, 30)]]),
    'ma':  (0x11F2A, [[(140, 460), C(100, 420, 90, 380, 90, 330), (90, 120), C(90, 40, 150, 0, 230, 0), (370, 0), C(450, 0, 510, 40, 510, 120),
                       (510, 330), C(510, 380, 500, 420, 460, 460)], [(90, 240), C(200, 200, 400, 200, 510, 240)]]),
    'ya':  (0x11F2B, [[(240, 250), C(200, 170, 60, 180, 60, 300), C(60, 420, 240, 430, 240, 300), (240, 100), C(240, 30, 290, 0, 350, 0),
                       (450, 0), C(520, 0, 540, 40, 540, 100), (540, 440)], [(390, 440), (390, 10)]]),
    'ra':  (0x11F2C, [[(210, 760), (250, 790), (250, -90), C(250, -160, 350, -160, 350, -90), (350, 790), (390, 760)]]),
    'la':  (0x11F2D, [[(490, 400), C(410, 470, 150, 480, 100, 300), C(60, 140, 150, 0, 300, 0), (520, 0)],
                      [(520, 0), C(490, 120, 420, 150, 350, 150), C(250, 150, 220, 220, 240, 280), C(260, 360, 360, 370, 390, 300)]]),
    'wa':  (0x11F2E, [cincin(300, 150, 180, 150), [(300, 300), (300, 450)], [(240, 400), (360, 400)]]),
    'śa':  (0x11F2F, [[(110, 0), C(100, 250, 190, 380, 300, 380), C(410, 380, 500, 250, 490, 0)], [(130, 180), (470, 180)], [(240, 500), (300, 390), (360, 500)]]),
    'ṣa':  (0x11F30, [[(100, 350), C(100, 450, 200, 460, 220, 380), C(230, 300, 140, 250, 130, 150), C(120, 40, 230, 0, 310, 0),
                       C(420, 0, 500, 60, 500, 200), (500, 460)], [(130, 150), C(140, 260, 280, 260, 280, 160), C(280, 90, 220, 70, 180, 90)]]),
    'sa':  (0x11F31, [[(100, 70), C(60, 160, 110, 250, 200, 240)], [(170, 450), C(200, 460, 230, 440, 230, 400), (230, 100), C(230, 30, 280, 0, 350, 0), (410, 0),
                       C(480, 0, 510, 40, 510, 120), (510, 440)]]),
    'ha':  (0x11F32, [[(80, 330), C(80, 450, 220, 450, 220, 350), (220, 60), C(220, 10, 260, 0, 300, 0), (360, 0), (360, 300),
                       C(360, 420, 540, 420, 540, 300), (540, 0)]]),
}
# Jarak (x pusat) jangkar atas dan bawah untuk huruf yang pusat visualnya bukan tengah kotak
PUSAT = {'ka': 300, 'jha': 300, 'ña': 300, 'ra': 300}

# ---------------- Vokal mandiri ----------------
VOKAL = {
    'a':  (0x11F04, [[(170, 700), (140, 570), C(120, 470, 230, 440, 330, 470)], [(330, 640), (330, -80), C(330, -170, 435, -170, 435, -80), (435, 40)],
                     [(470, 640), (470, 360), C(470, 290, 420, 270, 340, 290)]]),
    'ā':  (0x11F05, [[(170, 700), (140, 570), C(120, 470, 230, 440, 330, 470)], [(330, 640), (330, -80), C(330, -170, 435, -170, 435, -80), (435, 40)],
                     [(470, 640), (470, 360), C(470, 290, 420, 270, 340, 290)], [(430, 200), C(500, 220, 540, 180, 540, 120), (540, -130)]]),
    'i':  (0x11F06, [[(120, 300), C(80, 460, 260, 470, 300, 380), C(340, 470, 520, 460, 480, 300)], [(110, 140), C(80, -10, 260, -20, 300, 70), C(340, -20, 520, -10, 490, 140)],
                     [(120, 300), (490, 140)]]),
    'ī':  (0x11F07, [[(120, 330), C(110, 440, 230, 450, 300, 400), (480, 400), (480, 10)]], ((170, 40, 46), (320, 40, 46))),
    'u':  (0x11F08, [[(400, 460), C(460, 440, 470, 360, 410, 340), (130, 100), C(100, 40, 150, 0, 230, 0), (470, 0)]]),
    'ū':  (0x11F09, [[(400, 460), C(460, 440, 470, 360, 410, 340), (130, 100), C(100, 40, 150, 0, 230, 0), (470, 0)], [(470, 0), (520, -120)]]),
    'e':  (0x11F0E, [cincin(300, 210, 210, 210), [(250, 250), C(250, 330, 380, 330, 380, 230), C(380, 150, 300, 120, 260, 160)]]),
    'ai': (0x11F0F, [[(90, 300), C(90, 450, 260, 450, 290, 300), (290, 100), C(290, 20, 340, 0, 400, 0), C(480, 0, 510, 40, 510, 120), (510, 440)],
                     [(90, 300), C(90, 100, 120, 0, 200, 0), C(260, 0, 290, 40, 290, 100)]]),
    'o':  (0x11F10, [[(130, 330), C(130, 450, 300, 470, 330, 380), C(350, 300, 170, 200, 130, 80), C(130, 10, 200, 0, 260, 0), (470, 0), (500, 60)]]),
}

g_info = {}   # nama → (atas_x, atas_y, bawah_x, bawah_y)


def huruf(nama, kode, jalur, titik_=()):
    g = f.createChar(kode, nama)
    gambar(g, jalur, titik_=titik_)
    x0, y0, x1, y1 = g.boundingBox()
    geser = SISI - x0
    g.transform(psMat.translate(geser, 0))
    g.width = int(x1 - x0 + 2 * SISI)
    cx = (PUSAT.get(nama, (x0 + x1) / 2)) + geser
    g.addAnchorPoint('atas', 'base', cx, max(y1, TINGGI) + 40)
    g.addAnchorPoint('bawah', 'base', cx, min(y0, 0) - 40)
    g.glyphclass = 'baseglyph'
    return g, geser


f.addLookup('jangkar-atas', 'gpos_mark2base', (), (('mark', SKRIP),))
f.addLookupSubtable('jangkar-atas', 'jangkar-atas-1')
f.addAnchorClass('jangkar-atas-1', 'atas')
f.addLookup('jangkar-bawah', 'gpos_mark2base', (), (('mark', SKRIP),), 'jangkar-atas')
f.addLookupSubtable('jangkar-bawah', 'jangkar-bawah-1')
f.addAnchorClass('jangkar-bawah-1', 'bawah')
f.addLookup('susun-bawah', 'gpos_mark2mark', (), (('mkmk', SKRIP),))
f.addLookupSubtable('susun-bawah', 'susun-bawah-1')
f.addAnchorClass('susun-bawah-1', 'bawah2')
f.addLookup('pasangan', 'gsub_ligature', (), (('ccmp', SKRIP),))
f.addLookupSubtable('pasangan', 'pasangan-1')

for nama, (kode, jalur) in KONS.items():
    g, geser = huruf(nama, kode, jalur)
    # Pasangan: konsonan yang diperkecil di bawah huruf sebelumnya (tanda tanpa lebar)
    x0, y0, x1, y1 = g.boundingBox()
    cx = PUSAT.get(nama, (x0 - geser + x1 - geser) / 2)
    s = SKALA_SUB
    atas = max(y1, TINGGI) if nama in ('ra', 'ka') else TINGGI
    p = f.createChar(-1, nama + '.sub')
    if nama == 'ra':   # pasangan ra: kait pendek di bawah (seperti cakra Kawi), bukan ra utuh yang diperkecil
        gambar(p, [[(0, -30), (0, -150), C(0, -215, -60, -230, -110, -190)]], tebal=TEBAL * 0.8)
    else:
        gambar(p, jalur, tebal=TEBAL * 0.8, matriks=(s, -cx * s, -60 - atas * s))
    p.width = 0
    p.glyphclass = 'mark'
    b = p.boundingBox()
    p.addAnchorPoint('bawah', 'mark', 0, 0)
    p.addAnchorPoint('bawah2', 'basemark', 0, b[1] - 30)
    p.addAnchorPoint('bawah2', 'mark', 0, 0)
    p.addPosSub('pasangan-1', ('uni11F42', nama))

for nama, (kode, *isi) in VOKAL.items():
    huruf('v' + nama, kode, isi[0], titik_=isi[1] if len(isi) > 1 else ())

# jña = ja dengan pasangan ña
g = f.createChar(0x11F33, 'jña')
g.addReference('ja'); g.width = f['ja'].width
ax = [a for a in f['ja'].anchorPoints if a[0] == 'bawah'][0]
g.addReference('ña.sub', psMat.translate(ax[2], ax[3]))
for a in f['ja'].anchorPoints:
    g.addAnchorPoint(a[0], a[1], a[2], a[3] - (260 if a[0] == 'bawah' else 0))
g.glyphclass = 'baseglyph'


# ---------------- Tanda (dirujuk ke jangkar; titik 0,0 = jangkar) ----------------
def tanda(kode, nama, jangkar, jalur, titik_=(), tebal=TEBAL * 0.85):
    g = f.createChar(kode, nama)
    gambar(g, jalur, tebal=tebal, titik_=titik_)
    g.width = 0
    g.glyphclass = 'mark'
    g.addAnchorPoint(jangkar, 'mark', 0, 0)
    if jangkar == 'bawah':
        g.addAnchorPoint('bawah2', 'mark', 0, 0)
    return g

tanda(0x11F36, 'wulu', 'atas', [cincin(0, 95, 62)])                                        # i: lingkaran di atas
tanda(0x11F37, 'wulu-dirgha', 'atas', [cincin(0, 95, 62)], titik_=((0, 95, 26),))           # ī: lingkaran bertitik
tanda(0x11F40, 'pepet', 'atas', [[(-70, 130), C(-70, 50, 70, 50, 70, 130)]])                 # ĕ (Jawa Kuno): mangkuk kecil
tanda(0x11F41, 'virama', 'atas', [[(-75, 120), C(-60, 50, 60, 50, 75, 120)], [(-75, 120), (-95, 150)]])   # virama: lengkung di atas
tanda(0x11F01, 'anusvara', 'atas', [cincin(0, 70, 34)], tebal=TEBAL * 0.6)                  # ṁ: lingkaran kecil
tanda(0x11F00, 'candrabindu', 'atas', [[(-80, 110), C(-70, 40, 70, 40, 80, 110)]], titik_=((0, 160, 26),))
tanda(0x11F02, 'repha', 'atas', [[(-40, 60), C(-40, 160, 60, 170, 80, 120)]])
tanda(0x11F38, 'suku', 'bawah', [[(0, -10), (0, -170), C(0, -235, 60, -240, 85, -200)]])     # u: kait di bawah
tanda(0x11F39, 'suku-dirgha', 'bawah', [[(0, -10), (0, -190), C(0, -260, 100, -260, 110, -190), (110, -110)]])
tanda(0x11F3A, 'ṛ', 'bawah', [[(20, -10), C(-80, -60, -80, -190, 30, -210)]])
tanda(0x11F42, 'uni11F42', 'bawah', [])

# Vokal mandiri ṛ ṝ ḷ ḹ (tidak ada di prasasti Pallawa): ra/la dengan tanda ṛ di bawah
def susun(kode, nama, dasar, tanda_):
    g = f.createChar(kode, nama)
    g.addReference(dasar); g.width = f[dasar].width
    bx, by = [(a[2], a[3]) for a in f[dasar].anchorPoints if a[0] == 'bawah'][0]
    dy = 0
    for t in tanda_:
        g.addReference(t, psMat.translate(bx, by + dy)); dy -= 200
    for a in f[dasar].anchorPoints:
        g.addAnchorPoint(a[0], a[1], a[2], a[3] + (dy if a[0] == 'bawah' else 0))
    g.glyphclass = 'baseglyph'
susun(0x11F0A, 'vṛ', 'ra', ['ṛ'])
susun(0x11F0B, 'vṝ', 'ra', ['ṛ', 'ṛ'])
susun(0x11F0C, 'vḷ', 'la', ['ṛ'])
susun(0x11F0D, 'vḹ', 'la', ['ṛ', 'ṛ'])   # penyambung pasangan: tak terlihat (dibentuk lewat ligatur)

# Tanda berjarak: ā sesudah huruf, e (dan ai) sebelum huruf (diurutkan ulang oleh penata huruf)
def berjarak(kode, nama, jalur, lebar, titik_=()):
    g = f.createChar(kode, nama)
    gambar(g, jalur, titik_=titik_)
    g.width = lebar
    g.glyphclass = 'baseglyph'
    return g

berjarak(0x11F34, 'tarung', [[(-10, 440), (60, 440), C(95, 440, 110, 415, 110, 380), (110, 40)]], 170)
berjarak(0x11F35, 'tarung2', [[(-10, 440), (60, 440), C(95, 440, 110, 415, 110, 380), (110, 40)]], 170)
berjarak(0x11F3E, 'taling', [[(150, 440), (110, 440), C(80, 440, 70, 420, 70, 390), (70, 120), C(70, 60, 90, 40, 140, 40)]], 170)
berjarak(0x11F3F, 'taling-ai', [[(150, 440), (110, 440), C(80, 440, 70, 420, 70, 390), (70, 120), C(70, 60, 90, 40, 140, 40)],
                                [(280, 540), C(280, 600, 360, 620, 420, 580), C(480, 540, 560, 560, 560, 620)]], 170)
berjarak(0x11F03, 'visarga', [], 160, titik_=((80, 330, 42), (80, 120, 42)))
berjarak(0x11F43, 'danda', [[(120, 520), C(140, 380, 140, 150, 110, 0)]], 230)
berjarak(0x11F44, 'danda2', [[(100, 520), C(120, 380, 120, 150, 90, 0)], [(200, 520), C(220, 380, 220, 150, 190, 0)]], 300)

# Lingkaran putus-putus untuk menampilkan tanda sendirian
g = f.createChar(0x25CC, 'uni25CC')
gambar(g, [], titik_=[(300 + 170 * __import__('math').cos(t * 0.5236), 230 + 170 * __import__('math').sin(t * 0.5236), 20) for t in range(12)])
g.width = 600; g.glyphclass = 'baseglyph'
g.addAnchorPoint('atas', 'base', 300, TINGGI + 40); g.addAnchorPoint('bawah', 'base', 300, -40)

for kode, lebar in [(0x20, 330), (0xA0, 330), (0x200B, 0), (0x200C, 0), (0x200D, 0)]:
    g = f.createChar(kode); g.width = lebar

f.selection.all(); f.round(); f.canonicalContours(); f.canonicalStart()
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
for ext in ('woff2', 'ttf'):
    f.generate(os.path.join(AKAR, 'fonts', 'Yupa-Regular.' + ext))
print('font selesai', len([g for g in f.glyphs()]))
