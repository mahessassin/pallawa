# Bangun ~/alih-aksara-pallawa/index.html dari halaman Jawa (pola yang sama dengan buat-kawi.py; mesinnya turunan mesin Kawi)
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def kawi(*teks, pasangan=True):
    js = 'const J=require(%s);console.log(JSON.stringify(%s.map(t=>J.alihAksara(t,{pasangan:%s,ejaan:"ilmiah"}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if pasangan else 'false')
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(NAMA, SALAM, JUDUL, RAHAYU, KUTIPAN, WYANJANA, SANDH, SWARA_A, PASANGAN, ANGKA_A, PADA_A, TANYA_A) = kawi(
    'Mahésa Muhammad Élba', 'Swasti', 'Pallawa', 'Svasti', 'Yūpa', 'Vyañjana', 'Cihna', 'Svara', 'Saṁyoga', 'Saṅkhyā', 'Daṇḍa', 'Praśna')
CONTOH_PASANGAN, CONTOH_PANGKON = kawi('saptā', 'tan')[0], kawi('tan')[0]
KA = '\U00011F12'
LANG = 'sa-Kawi'

# ---------------- Kepala dokumen ----------------
DESK = 'Tulis aksara Pallawa, aksara prasasti Yupa Kutai dan Tarumanagara, dari huruf Latin (ejaan Sanskerta IAST atau ejaan sehari-hari), lengkap dengan pasangan dan tanda vokal. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
assert DESK_LAMA in s
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Pallawa · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Pallawa Online: Latin ke Aksara Pallawa (Prasasti Yupa dan Tarumanagara) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Pallawa: Latin ⇄ aksara Pallawa dengan pasangan')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/pallawa')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/pallawa'")
s = s.replace('aksara-jawa.png', 'aksara-pallawa.png')
rep('content="#efe5d6" media', 'content="#ebe7ee" media')
rep('content="#1e1712" media', 'content="#17141c" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', f'content="Alih aksara Pallawa: tulisan {JUDUL} pada prasasti batu"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/Yupa-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Pallawa, aksara prasasti Yupa Kutai dan prasasti Tarumanagara, dan sebaliknya. Pallawa belum ada di Unicode, jadi ditulis dengan kode Unicode Kawi dan ditampilkan dengan font Yupa buatan situs ini. Ada pasangan bertumpuk, tanda vokal, virama, ejaan Sanskerta IAST dan ejaan sehari-hari, uraian tiap suku kata, editor gambar, dan kutipan prasasti Yupa, Ciaruteun, serta seloka Sanskerta. Tampilannya ungu nila dan batu, dengan prasasti batu yang berkilau mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Pallawa';src:url('fonts/Yupa-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:125%;unicode-range:U+25CC,U+11F00-11F44}\n"
       "@font-face{font-family:'Aksara Kawi';src:url('fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+11F45-11F5F}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Pallawa','Aksara Kawi'")
s = s.replace('"Aksara Jawa"', '"Aksara Pallawa"')

# Palet ungu nila dan batu
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#ebe7ee,#17141c);--g1:light-dark(#bfb2d0,#5a4c70);--g2:light-dark(#cdc3db,#4a3e5c);--g3:light-dark(#dbd4e5,#3a3148);--g4:light-dark(#e7e2ee,#29233a);\n'
       ' --aksen:light-dark(#5b3f8c,#c4aef0);\n'
       ' --lempeng-garis:light-dark(#3f2c66,#c4aef0);--lempeng-isi:light-dark(#f1eef3,#221e2a);--kilau:light-dark(#ffffff,#e4d9f7);--bulan:light-dark(#efebf3,#1f1a27);--aksen-ink:light-dark(#ffffff,#160f22);\n'
       ' --bg:light-dark(#f7f5f9,#121016);--card:light-dark(#fdfcfe,#1b1820);--ink:light-dark(#26202f,#ece6f3);\n'
       ' --soft:light-dark(#6b6276,#b0a6bd);--line:light-dark(#e4dfea,#352f3f);--hover:light-dark(#efeaf4,#26212e);\n'
       ' --aks:light-dark(#26202f,#efe9f6);')
for a, b in [('#3a2717', '#26202f'), ('%233a2717', '%2326202f'), ('#8b5a2b', '#5b3f8c'), ('#e0b787', '#c4aef0'),
             ('#6e4520', '#3f2c66'), ('#f8f1e6', '#f3f0f6')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "andesit: ['#d9d6dc', '#9d97a6']")
rep("sogan: ['#5a3518', '#26140a']", "nila: ['#33245a', '#120c22']")
s = s.replace("['#5b3f8c', 'soga']", "['#5b3f8c', 'ungu nila']").replace("['#26202f', 'cokelat sogan']", "['#26202f', 'hitam batu']")

# ---------------- Hero: lempeng prasasti ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 708px}\n'
    '.lempeng-svg text{font-family:\'Aksara Pallawa\',\'Aksara Kawi\',sans-serif;fill:var(--lempeng-garis)}\n'
    '.lempeng-svg .samar text{opacity:.45}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(100px,11vw,130px);height:calc(100% - clamp(230px,22vw,260px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:60px;right:-30px;height:180px;width:auto;max-width:none}')

BARIS = kawi("Allāh sub'hānahu wa ta'ālā,", 'śrīmataḥ śrī-narendrasya,', 'Mahésa Muhammad Élba,', 'svasti.')
import random
random.seed(11)
SAMAR = kawi('kuṇḍuṅgasya mahātmanaḥ putro śvavarmmo vikhyātaḥ', 'vaṅśakarttā yathāṅśumān tasya putrā mahātmānaḥ',
             'trayas traya ivāgnayaḥ teṣān trayāṇām pravaraḥ', 'tapobaladamānvitaḥ śrī mūlavarmmā rājendro', 'yaṣṭvā bahusuvarṇṇakam tasya yajñasya yūpo')
# Bercak aus: elips tak beraturan berwarna batu yang menutupi sebagian pahatan
BERCAK = ''.join(f'<ellipse cx="{random.randint(110, 420)}" cy="{random.randint(445, 690)}" rx="{random.randint(14, 46)}" ry="{random.randint(6, 16)}" transform="rotate({random.randint(-12, 12)})" />' for _ in range(16))
AUS = ''.join(f'<text x="{116 + (k % 2) * 6}" y="{470 + k * 46}">{t}</text>' for k, t in enumerate(SAMAR))
LEMPENG = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".6"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
      <!-- Batu prasasti: puncak berbentuk kurawal, sisi dan dasar tidak rata, tertanam di tanah -->
      <clipPath id="dalam-batu"><rect x="104" y="440" width="306" height="262"/></clipPath>
      <path id="batu" d="M98,706 C95,640 92,560 93,480 C94,400 96,330 99,282 C101,248 104,226 110,206 C152,190 198,166 232,128 C246,112 254,96 262,74 C270,96 278,112 292,128 C326,166 372,190 414,206 C420,226 424,250 426,284 C429,332 431,400 431,480 C432,560 429,640 426,706 C380,712 330,708 262,710 C196,712 148,708 98,706 Z"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="370" r="230" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
      <path d="M300,520 C360,506 410,534 470,520 S560,508 600,518"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Pahatan dalam aksara Pallawa: nama Allah Subhanahu wa Ta'ala, kata pembuka prasasti Yupa Kutai "śrīmataḥ śrī-narendrasya"
           (sang raja yang mulia), nama pembuat "Mahésa Muhammad Élba", dan "svasti" (selamat). Baris bawah: lanjutan prasasti Yupa yang sudah aus. -->
      <g id="lempeng" role="presentation">
        <use href="#batu" transform="translate(14 6)" fill="var(--g2)"/>
        <use href="#batu" fill="var(--lempeng-isi)"/>
        <use href="#batu" fill="url(#kilau)"/>
        <g fill="none" stroke="var(--lempeng-garis)" stroke-linecap="round" stroke-linejoin="round">
          <use href="#batu" stroke-width="3.2"/>
          <path d="M120,236 C190,228 330,228 404,238" stroke-width="1.3" opacity=".4"/>
          <path d="M140,690 l12,-20 l-5,-12 l10,-18" stroke-width="1.2" opacity=".4"/>
          <path d="M392,250 l-8,14 l6,10 l-6,12" stroke-width="1.2" opacity=".35"/>
          <path d="M300,150 l-6,12" stroke-width="1.2" opacity=".35"/>
        </g>
        <g fill="var(--lempeng-garis)" opacity=".18">
          <circle cx="136" cy="420" r="2"/><circle cx="398" cy="430" r="2.5"/><circle cx="170" cy="660" r="1.8"/><circle cx="360" cy="672" r="2"/><circle cx="290" cy="186" r="1.6"/><circle cx="214" cy="170" r="1.4"/>
        </g>
        <g clip-path="url(#dalam-batu)">
          <g font-size="24" opacity=".22">{AUS}</g>
          <g fill="var(--lempeng-isi)" opacity=".85" transform="rotate(0)">{BERCAK}</g>
        </g>
        <g font-size="23">
          <text x="118" y="282">{BARIS[0]}</text>
          <text x="118" y="326">{BARIS[1]}</text>
          <text x="118" y="370" class="nama">{BARIS[2]}</text>
          <text x="118" y="414">{BARIS[3]}</text>
        </g>
      </g>
      <path d="M40,708 C120,700 180,716 262,710 C350,704 420,716 486,706" fill="none" stroke="var(--g1)" stroke-width="2" stroke-linecap="round"/>
      <path d="M70,730 C150,724 230,736 300,730 C360,726 420,734 460,728" fill="none" stroke="var(--g1)" stroke-width="1.4" stroke-linecap="round" opacity=".7"/>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', LEMPENG + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: prasasti batu memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik prasasti: kilau menyapu permukaan batu")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -80 + (1 - (1 - p) ** 3) * 600;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Pallawa';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../kawi/" title="Alih aksara Kawi">Aksara Kawi</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Pallawa</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#kutipan">Kutipan</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SALAM}</span> Svasti, salam sejahtera</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Pallawa</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#kutipan">Kutipan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../kawi/">Aksara Kawi</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Aksara prasasti tertua di Nusantara: Yupa Kutai dan prasasti Tarumanagara. Ketik dalam huruf Latin, aksara Pallawa langsung muncul, lengkap dengan pasangan bertumpuk dan tanda vokal. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi situs ini memakai kode aksara Kawi.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const J=require(%s);console.log(JSON.stringify(J.analisis("Pallawa",{ejaan:"ilmiah"}).map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Pallawa di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
HURUF_KHUSUS = [('ā', 'a panjang'), ('ī', 'i panjang'), ('ū', 'u panjang'), ('ĕ', 'pĕpĕt (Jawa Kuno, Melayu)'),
                ('ṛ', 'r vokal'), ('ṝ', 'r vokal panjang'), ('ḷ', 'l vokal'),
                ('ṅ', 'nga'), ('ñ', 'nya'), ('ṭ', 'ṭa retrofleks'), ('ḍ', 'ḍa retrofleks'), ('ṇ', 'ṇa retrofleks'),
                ('ś', 'śa (sa palatal)'), ('ṣ', 'ṣa (sa retrofleks)'), ('ṁ', 'anusvara'), ('ḥ', 'visarga')]
papan = ''.join(f'<button type="button" data-h="{h}" title="{t}" aria-label="{h}, {t}">{h}</button>' for h, t in HURUF_KHUSUS)
potong('<span class="lbl-alat"><button type="button" id="tik-e-hp"', '<button type="button" id="hapus-hp"',
       '<span class="lbl-alat"><button type="button" id="hapus-hp"')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    f'''<textarea id="latin" spellcheck="false" autocomplete="off">Śrīmataḥ śrī-narendrasya kuṇḍuṅgasya mahātmanaḥ,
putro śvavarmmo vikhyātaḥ.</textarea>
      <div class="papan hanya-maju" id="papan" role="group" aria-label="Sisipkan huruf berdiakritik">{papan}</div>''')
potong('        <button type="button" id="tik-e" class="hanya-maju">Sisipkan é</button>', '<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>',
       '<button type="button" id="pb-acak" class="hanya-maju">Kutipan acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Pallawa yang disalin dari situs ini (atau teks aksara Kawi). Hasilnya memakai ejaan ilmiah (ā, ṅ, ś, dan seterusnya).</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       '<p class="cat hanya-maju">Ejaan ilmiah Jawa Kuno: <b>e</b> = taling, <b>ĕ</b> = pĕpĕt, <b>o</b> = taling tarung. '
       'Ketikan mudah: <b>aa ii uu</b> → ā ī ū, <b>ng</b> → ṅ, <b>ny</b> → ñ, <b>sh</b> → ś, <b>.t .d .n .s .r .m .h</b> → ṭ ḍ ṇ ṣ ṛ ṁ ḥ (<b>n\'y</b> untuk n + y), atau pakai tombol huruf di atas. '
       'Vokal di awal kata ditulis dengan aksara swara (vokal mandiri). Konsonan rangkap ditumpuk: <b>r</b> sebelum konsonan ditulis ra dengan pasangan, tanpa layar. Konsonan akhir diberi virama. Koma dan titik menjadi danda <span class="aks">𑽃</span> dan danda ganda <span class="aks">𑽄</span>.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Pallawa</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Pallawa di aplikasi lain?</b> Teks yang disalin memakai kode aksara Kawi. Di perangkat lain tampil sebagai aksara Kawi, atau sebagai Pallawa bila font Yupa dipasang. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/Yupa-Regular.ttf" download>Unduh font Yupa</a>')

# CSS papan huruf
rep('.e-cepat{display:none}',
    '.e-cepat{display:none}\n'
    '.papan{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 0}\n'
    '.papan button{min-width:40px;min-height:36px;padding:0 10px;font:400 20px/1 var(--serif);color:var(--aksen);background:var(--hover);border-color:var(--line)}\n'
    '.papan button:hover{border-color:var(--aksen)}')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #hapus{display:none}\n  .papan{order:2;margin:8px 0 0}.papan button{min-width:36px;min-height:38px;padding:0 8px}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;", "  const { alihAksara, analisis, balik, WYANJANA, SWARA } = window.AksaraPallawa;")
s = s.replace("'aksj-'", "'akspl-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Pallawa')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Pallawa';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Pallawa' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'sa-Kawi' : 'sa';\n    latin.lang = a === 'maju' ? 'sa' : 'sa-Kawi';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Svasti', 'Kutai', 'Mūlavarmman', 'Kuṇḍuṅga', 'Pūrṇṇavarmman', 'Tārumanagara', 'yūpa', 'dharma', 'Śrīvijaya'];")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const K = n => String.fromCodePoint(n);
  const KONS = ['k', 'kh', 'g', 'gh', 'ṅ', 'c', 'ch', 'j', 'jh', 'ñ', 'ṭ', 'ṭh', 'ḍ', 'ḍh', 'ṇ', 't', 'th', 'd', 'dh', 'n', 'p', 'ph', 'b', 'bh', 'm', 'y', 'r', 'l', 'w', 'ś', 'ṣ', 's', 'h', 'jñ'];
  $('g-swara').innerHTML = ['a', 'ā', 'i', 'ī', 'u', 'ū', 'ṛ', 'ṝ', 'ḷ', 'ḹ', 'e', 'ai', 'o'].map(l => tile(SWARA[l], l)).join('');
  $('g-wyanjana').innerHTML = KONS.map(l => tile(WYANJANA[l], l + 'a')).join('');
  // Pasangan ditampilkan menempel pada lingkaran titik (◌) sebagai pengganti aksara di depannya
  $('g-pasangan').innerHTML = KONS.map(l => tile('◌' + K(0x11F42) + WYANJANA[l], l + 'a')).join('');
  const SANDHANGAN = [['kā', 'ā'], ['ki', 'i'], ['kī', 'ī'], ['ku', 'u'], ['kū', 'ū'], ['kṛ', 'ṛ'], ['ke', 'e'], ['kai', 'ai'], ['ko', 'o'],
    ['kĕ', 'pĕpĕt'], ['kaṁ', 'anusvara'], ['kam̐', 'candrabindu'], ['kaḥ', 'visarga'], ['k', 'virama']];
  $('g-sandhangan').innerHTML = SANDHANGAN.map(([l, n]) => tile(alihAksara(l), l, n)).join('');
  $('g-angka').innerHTML = [...Array(10)].map((_, i) => tile(K(0x11F50 + i), String(i))).join('');
  const PADA = [[0x11F43, ',', 'danda'], [0x11F44, '.', 'danda ganda']];
  $('g-pada').innerHTML = PADA.map(([c, l, n]) => tile(K(c), l, n, l || K(c))).join('');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
  // Papan huruf berdiakritik di bawah kotak Latin; tidak mengambil fokus agar keyboard HP tetap terbuka
  $('papan').addEventListener('pointerdown', e => { if (e.target.closest('button')) e.preventDefault(); });
  $('papan').addEventListener('click', e => { const b = e.target.closest('button[data-h]'); if (b) sisip(b.dataset.h); });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin dengan kode aksara Kawi. Pasang font Yupa agar tampil sebagai Pallawa, atau pakai Buat gambar.' : 'Tersalin';")
potong("  $('tik-e').addEventListener('click', () => sisip('é'));", "  $('hapus-hp').addEventListener('click', () => $('hapus').click());",
       "  $('hapus-hp').addEventListener('click', () => $('hapus').click());")

# ---------------- Kutipan (pengganti paribasan) ----------------
KUTIPAN_DATA = [
    {'l': 'Śrīmataḥ śrī-narendrasya kuṇḍuṅgasya mahātmanaḥ,\nputro śvavarmmo vikhyātaḥ vaṅśakarttā yathāṅśumān.',
     'a': 'Sang Maharaja Kundungga yang amat mulia mempunyai putra yang termasyhur, Sang Aswawarman namanya, yang seperti Sang Ansuman (dewa Matahari) menumbuhkan keluarga yang mulia.',
     's': 'Prasasti Yupa, Kutai, Kalimantan Timur, sekitar abad ke-5'},
    {'l': 'Śrī mūlavarmmā rājendro yaṣṭvā bahusuvarṇṇakam,\ntasya yajñasya yūpo yaṁ dvijendrais samprakalpitaḥ.',
     'a': 'Sang Mulawarman, raja yang mulia, telah mengadakan kenduri emas amat banyak; untuk kenduri itulah tugu (yupa) ini didirikan oleh para brahmana.',
     's': 'Prasasti Yupa, Kutai'},
    {'l': 'Vikkrāntasyāvanipateḥ śrīmataḥ pūrṇṇavarmmaṇaḥ,\ntārumanagarendrasya viṣṇor iva padadvayam.',
     'a': 'Inilah sepasang telapak kaki yang seperti kaki Dewa Wisnu, telapak kaki Sang Purnawarman yang mulia, raja negeri Taruma yang gagah berani di dunia.',
     's': 'Prasasti Ciaruteun, Tarumanagara, Bogor, abad ke-5'},
    {'l': 'Dharmo rakṣati rakṣitaḥ.', 'a': 'Kebenaran melindungi siapa yang menjaganya.', 's': 'Seloka Sanskerta, Manusmṛti 8.15'},
    {'l': 'Vasudhaiva kuṭumbakam.', 'a': 'Seluruh dunia adalah satu keluarga.', 's': 'Seloka Sanskerta, Mahā Upaniṣad'},
]
for k in KUTIPAN_DATA:
    k['x'] = kawi(k['l'])[0]
kartu_kutipan = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x']).replace(chr(10), '<br>')}</p><p class="l" lang="sa">{html.escape(k['l'].replace("n'y", 'ny')).replace(chr(10), '<br>')}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(KUTIPAN_DATA))
KUTIPAN_HTML = f'''<section class="kt" id="kutipan"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{KUTIPAN}</span> Prasasti dan seloka</p>
    <h2>Kutipan prasasti Pallawa</h2>
    <p class="isi">Petikan prasasti Yupa dari Kutai dan prasasti Ciaruteun dari Tarumanagara, prasasti tertua di Nusantara yang ditulis dengan aksara Pallawa dalam bahasa Sanskerta, ditambah dua seloka terkenal. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu_kutipan}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', KUTIPAN_HTML)

KUTIPAN_CSS = '''
/* Kutipan prasasti */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:26px;line-height:2;color:var(--aks);margin:0}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', KUTIPAN_CSS + '\n/* Arah & uraian */')

KUTIPAN_JS = '''<script>
{
  // Kutipan prasasti: tulis ke alat atau jadikan gambar
  const { alihAksara } = window.AksaraPallawa;
  const $ = id => document.getElementById(id);
  const KUTIPAN = %s;
  const isi = t => { window.pilihEjaan?.('ilmiah'); const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  // Ikuti pilihan spasi di alat alih aksara
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { f.querySelector('.aks').innerHTML = alihAksara(KUTIPAN[f.dataset.i], { pasangan: true, spasi, ejaan: 'ilmiah' }).replace(/\\n/g, '<br>'); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = KUTIPAN[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.pilihEjaan?.('ilmiah'); window.editorAksara?.muat(t, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kutipan acak" di alat alih aksara (hanya yang pendek)
  const pendek = KUTIPAN.filter(t => !t.includes('\\n'));
  $('pb-acak').addEventListener('click', () => isi(pendek[Math.floor(Math.random() * pendek.length)]));
}
</script>''' % json.dumps([k['l'] for k in KUTIPAN_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', KUTIPAN_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan tanda aksara Pallawa</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk huruf mengikuti prasasti abad ke-5 sampai ke-7. Kodenya kode Unicode Kawi, karena Pallawa belum ada di Unicode.</p>
  </div>
  <h3>Svara <span class="aks" aria-hidden="true">{SWARA_A}</span><small>vokal mandiri, untuk vokal di awal kata atau sesudah vokal lain; ṛ, ṝ, ḷ, ḹ tidak ditemukan di prasasti</small></h3>
  <div class="grid" id="g-swara"></div>
  <h3>Vyañjana <span class="aks" aria-hidden="true">{WYANJANA}</span><small>konsonan, urutan Sanskerta: tenggorok, langit-langit, rongga atas, gigi, bibir</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Pasangan <span class="aks" aria-hidden="true">{PASANGAN}</span><small>konsonan kedua dalam gugus, ditumpuk di bawah; ra di bawah menjadi kait kecil</small></h3>
  <div class="grid" id="g-pasangan"></div>
  <h3>Tanda <span class="aks" aria-hidden="true">{SANDH}</span><small>tanda vokal, anusvara, visarga, dan virama; e dan ai ditulis di depan huruf</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Angka <span class="aks" aria-hidden="true">{ANGKA_A}</span><small>angka Pallawa belum diketahui pasti; ditampilkan dengan bentuk Kawi</small></h3>
  <div class="grid" id="g-angka"></div>
  <h3>Danda <span class="aks" aria-hidden="true">{PADA_A}</span><small>tanda baca: koma menjadi danda, titik menjadi danda ganda</small></h3>
  <div class="grid" id="g-pada"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
CONTOH_KARMA, CONTOH_SRI, CONTOH_ADA = kawi('karma', 'śrī', 'ada')
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: A. Pandey, <a href="https://www.unicode.org/L2/L2018/18083-pallava.pdf">Preliminary proposal to encode Pallava in Unicode</a> (L2/18-083, 2018); '
               '<a href="https://en.wikipedia.org/wiki/Pallava_script">Pallava script</a> (Wikipedia); daftar Script Encoding Initiative Berkeley.')
FAQ = [
    ('Apa itu aksara Pallawa?',
     'Aksara Pallawa adalah aksara turunan Brahmi yang berkembang di India Selatan pada masa Dinasti Pallawa, kira-kira abad ke-4 sampai ke-9. Aksara ini dibawa ke Asia Tenggara dan menjadi aksara tertua yang tercatat di Nusantara: tujuh prasasti Yupa dari Kutai di Kalimantan Timur (sekitar abad ke-5) dan prasasti-prasasti Tarumanagara di Jawa Barat seperti Ciaruteun dan Tugu ditulis dengan aksara Pallawa dalam bahasa Sanskerta. Dari aksara Pallawa lahir aksara Kawi, lalu aksara Jawa, Bali, Sunda, dan aksara-aksara Nusantara lain.',
     'Aksara Pallawa adalah aksara turunan Brahmi yang berkembang di India Selatan pada masa Dinasti Pallawa, kira-kira abad ke-4 sampai ke-9. Aksara ini dibawa ke Asia Tenggara dan menjadi aksara tertua yang tercatat di Nusantara: tujuh <b>prasasti Yupa</b> dari Kutai di Kalimantan Timur (sekitar abad ke-5) dan prasasti-prasasti <b>Tarumanagara</b> di Jawa Barat seperti Ciaruteun dan Tugu ditulis dengan aksara Pallawa dalam bahasa Sanskerta. Dari aksara Pallawa lahir <a href="../kawi/">aksara Kawi</a>, lalu aksara <a href="../jawa/">Jawa</a>, <a href="../bali/">Bali</a>, <a href="../sunda/">Sunda</a>, dan aksara-aksara Nusantara lain.'),
    ('Kenapa aksara Pallawa belum ada di Unicode?',
     'Unicode adalah standar huruf komputer. Pallawa baru diajukan lewat proposal awal oleh Anshuman Pandey pada 2018 (dokumen L2/18-083), dan sejak itu belum ada proposal lengkap. Karena itu situs ini menulis Pallawa dengan kode Unicode Kawi, aksara turunannya yang strukturnya sama: huruf, tanda vokal, virama, dan penyambung pasangan. Font Yupa buatan situs ini menampilkan kode itu dengan bentuk huruf Pallawa. Teks yang disalin ke tempat lain tampil sebagai aksara Kawi, jadi tetap terbaca, bukan kotak-kotak.',
     'Unicode adalah standar huruf komputer. Pallawa baru diajukan lewat proposal awal oleh Anshuman Pandey pada 2018 (dokumen L2/18-083), dan sejak itu belum ada proposal lengkap. Karena itu situs ini menulis Pallawa dengan <b>kode Unicode Kawi</b>, aksara turunannya yang strukturnya sama: huruf, tanda vokal, virama, dan penyambung pasangan. Font <b>Yupa</b> buatan situs ini menampilkan kode itu dengan bentuk huruf Pallawa. Teks yang disalin ke tempat lain tampil sebagai aksara Kawi, jadi tetap terbaca, bukan kotak-kotak. Untuk dibagikan dengan bentuk Pallawa, jadikan gambar dengan <a href="#gambar">editor gambar</a>, atau <a href="fonts/Yupa-Regular.ttf" download>unduh font Yupa</a>.<br><small>' + SUMBER_HTML + '</small>'),
    ('Bagaimana menulis ā, ṅ, ṭ, ś, dan huruf berdiakritik lainnya?',
     'Bawaannya alat ini memakai ejaan ilmiah Sanskerta (IAST), seperti dalam terjemahan prasasti. Huruf berdiakritik bisa diketik dengan tombol di bawah kotak Latin, atau dengan ketikan mudah: aa, ii, uu menjadi ā, ī, ū; ng menjadi ṅ; ny menjadi ñ; sh menjadi ś; .t .d .n .s .r .m .h menjadi ṭ ḍ ṇ ṣ ṛ ṁ ḥ. Pilih ejaan Sehari-hari untuk menulis bahasa Indonesia: e dibaca pĕpĕt dan é dibaca e.',
     'Bawaannya alat ini memakai <b>ejaan ilmiah Sanskerta</b> (IAST), seperti dalam terjemahan prasasti. Huruf berdiakritik bisa diketik dengan tombol di bawah kotak Latin, atau dengan ketikan mudah: <b>aa, ii, uu</b> menjadi ā, ī, ū; <b>ng</b> menjadi ṅ; <b>ny</b> menjadi ñ; <b>sh</b> menjadi ś; <b>.t .d .n .s .r .m .h</b> menjadi ṭ ḍ ṇ ṣ ṛ ṁ ḥ. Pilih ejaan <b>Sehari-hari</b> untuk menulis bahasa Indonesia: e dibaca pĕpĕt dan é dibaca e.'),
    ('Bagaimana konsonan rangkap dan konsonan akhir ditulis?',
     'Setiap huruf Pallawa berbunyi a. Konsonan rangkap ditulis bertumpuk: konsonan kedua diperkecil dan diletakkan di bawah konsonan pertama, misalnya śrī. Berbeda dengan aksara Kawi, r sebelum konsonan tidak ditulis dengan layar, tetapi dengan ra penuh yang diberi pasangan, misalnya karma. Konsonan di akhir kalimat diberi virama. Vokal di awal kata ditulis dengan huruf vokal mandiri, misalnya ada. Tanda e dan ai ditulis di depan huruf, dan o ditulis dengan tanda e di depan dan tanda ā di belakang.',
     f'Setiap huruf Pallawa berbunyi a. Konsonan rangkap ditulis <b>bertumpuk</b>: konsonan kedua diperkecil dan diletakkan di bawah konsonan pertama: <i>śrī</i> {A_(CONTOH_SRI)}. Berbeda dengan aksara Kawi, r sebelum konsonan tidak ditulis dengan layar, tetapi dengan ra penuh yang diberi pasangan: <i>karma</i> {A_(CONTOH_KARMA)}. Konsonan di akhir kalimat diberi <b>virama</b>. Vokal di awal kata ditulis dengan huruf vokal mandiri: <i>ada</i> {A_(CONTOH_ADA)}. Tanda e dan ai ditulis di depan huruf, dan o ditulis dengan tanda e di depan dan tanda ā di belakang.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Font Yupa digambar oleh Mahesa Muhammad Elba dengan goresan bulat, mengacu pada bentuk baku prasasti abad ke-7 dalam proposal awal Unicode Pallava dan daftar huruf Pallawa yang disusun Georg Bühler (1892). Bentuk huruf di prasasti Nusantara abad ke-5 sedikit berbeda dan beragam antarprasasti. Angka dan tanda hiasan ditampilkan dengan font Noto Sans Kawi. Font Yupa berlisensi SIL Open Font License 1.1.',
     'Font <b>Yupa</b> digambar oleh Mahesa Muhammad Elba dengan goresan bulat, mengacu pada bentuk baku prasasti abad ke-7 dalam proposal awal Unicode Pallava dan daftar huruf Pallawa yang disusun Georg Bühler (1892). Bentuk huruf di prasasti Nusantara abad ke-5 sedikit berbeda dan beragam antarprasasti. Angka dan tanda hiasan ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Kawi">Noto Sans Kawi</a>. Font Yupa berlisensi SIL Open Font License 1.1.'),
    ('Apakah alih aksara Pallawa ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Pallawa ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, Burung, Jawi, dan Minangkabau, serta font Sunda Pasangan, Tambo Alam, dan Yupa.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, dan <a href="../minang/">Minangkabau</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Pallawa</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/pallawa/'; node['image'] = 'https://aksara.terus.in/pallawa/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/pallawa/#aplikasi'; node['name'] = 'Alih Aksara Pallawa'
        node['url'] = 'https://aksara.terus.in/pallawa/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/pallawa/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Pallawa', 'Alih aksara aksara Pallawa ke Latin', 'Ejaan Sanskerta IAST dan ejaan sehari-hari',
                               'Pasangan bertumpuk dan virama', 'Uraian tiap suku kata', 'Editor gambar aksara Pallawa', 'Kutipan prasasti Yupa dan Tarumanagara', 'Font Yupa']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/pallawa/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{RAHAYU}<small>Svasti</small></div>\n    <p class="nuhun">Terima kasih kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Pallawa di halaman ini ditampilkan dengan font <a href="fonts/Yupa-Regular.ttf" download>Yupa</a> (SIL Open Font License 1.1) dengan kode Unicode Kawi; angka dan tanda hiasan dengan <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Kawi">Noto Sans Kawi</a>.\n    Ingin menulis aksara lain? Buka alih aksara <a href="../kawi/">Kawi</a>, <a href="../jawa/">Jawa</a>, <a href="../sunda/">Sunda</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, <a href="../minang/">Minangkabau</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Yupa © 2026 Mahesa Muhammad Elba; Noto Sans Kawi © The Noto Project Authors. Keduanya SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Pallawa%2C%20aksara%20prasasti%20Yupa')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fpallawa%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraPallawa')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraPallawa.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Svasti', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Svasti',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Dharmo rakṣati\\nrakṣitaḥ.', jenis: 'dua', ukuran: 84, ukuranLatin: 32, y: .46 })")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';",
    "  const HURUF_POLA = [...'" + ''.join(chr(c) for c in range(0x11F12, 0x11F33)) + "'];")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Pallawa di aksara.terus.in/pallawa';")
rep("document.fonts.load('400 100px \"Aksara Pallawa\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Pallawa\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Pallawa\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Pallawa\"', '{KA}'),")
# tombol é dan murda/swara di editor → ĕ
potong('<button type="button" id="g-tik-e" title="Sisipkan é" aria-label="Sisipkan é">é</button>', 'aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>',
       '<button type="button" id="g-tik-e" title="Sisipkan ĕ (pĕpĕt)" aria-label="Sisipkan ĕ">ĕ</button>')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')
rep("const t = $('g-src'); t.setRangeText('é', t.selectionStart, t.selectionEnd, 'end');",
    "const t = $('g-src'); t.setRangeText('ĕ', t.selectionStart, t.selectionEnd, 'end');")

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Pallawa').replace('alih aksara Jawa ini', 'alih aksara Pallawa ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/pallawa')
s = s.replace('aksara Jawa', 'aksara Pallawa').replace('Aksara Jawa', 'Aksara Pallawa')
s = s.replace('aksara <a href="../jawa/">Pallawa</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Metrik font Yupa: huruf tinggi dan pasangan bertumpuk butuh baris lebih renggang
rep('#hasil{min-height:240px;color:var(--aks);font-size:var(--ukuran,24px);line-height:1.9;', '#hasil{min-height:240px;color:var(--aks);font-size:var(--ukuran,24px);line-height:2.4;')
rep('.pamit{font-size:clamp(40px,5vw,60px);color:var(--ink);line-height:1.9}', '.pamit{font-size:clamp(40px,5vw,60px);color:var(--ink);line-height:2.1}')
rep('.kutip .aks{font-size:26px;line-height:2;', '.kutip .aks{font-size:26px;line-height:2.5;')
rep('h: L.ukuran * 1.85, garis: 1', 'h: L.ukuran * 2.0, garis: 1')
rep(': L.ukuran * 1.85) + pad * 1.4', ': L.ukuran * 2.0) + pad * 1.4')
rep('const by = y + b.s * .95;', 'const by = y + b.s * (b.latin ? .95 : 1.05);')
GAMBAR_A, = kawi('Gambar')
rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep('/* Paribasan */', '/* Kepala bagian kutipan */')
assert not re.search('[\uA980-\uA9DF]', s), 'masih ada aksara Jawa'
# Motif khas Kawi untuk pola editor dan latar bagian Huruf
# ---------------- Pilihan ejaan dan koreksi ketikan ----------------
# Contoh sandhangan di bagian Huruf memakai ejaan ilmiah (ke = taling), tidak mengikuti pilihan pengunjung
rep("tile(alihAksara(l), l, n)", "tile(alihAksara(l, { ejaan: 'ilmiah' }), l, n)")
import ketik
rep('<span class="lbl-alat"><button type="button" id="hapus-hp"',
    '<span class="lbl-alat"><span class="seg seg-ejaan" id="ejaan" role="group" aria-label="Ejaan Latin">'
    '<button type="button" data-ejaan="ilmiah" aria-pressed="true" title="Ejaan ilmiah Sanskerta (IAST): e = e, ĕ = pĕpĕt">Sanskerta</button>'
    '<button type="button" data-ejaan="sehari" aria-pressed="false" title="Seperti ejaan Indonesia: e = pĕpĕt, é = e">Sehari-hari</button></span>' + ketik.TOMBOL +
    '<button type="button" id="hapus-hp"')
rep('.e-cepat{display:none}', '.e-cepat{display:none}\n'
    '.lbl-baris{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}\n'
    '.lbl-alat{display:flex;gap:8px;align-items:center}\n'
    '.seg-ejaan button{min-height:30px;padding:0 11px;font-size:12.5px}.lbl-alat .tbl-pintasan{min-height:30px;padding:0 11px;font-size:12.5px}\n.lbl-alat button{white-space:nowrap}\n@media(max-width:440px){.lbl-alat .tbl-pintasan{padding:0 9px}.lbl-alat .lbl-pintasan{display:none}}\n'
    '.cat-sehari{display:none}:root[data-ejaan=sehari] .cat-ilmiah{display:none}:root[data-ejaan=sehari] .cat-sehari{display:inline}\n'
    + ketik.CSS + ketik.CSS_UTAMA)
rep('<p class="cat hanya-maju">Ejaan ilmiah Jawa Kuno: <b>e</b> = taling, <b>ĕ</b> = pĕpĕt, <b>o</b> = taling tarung. '
    'Ketikan mudah: <b>aa ii uu</b> → ā ī ū, <b>ng</b> → ṅ, <b>ny</b> → ñ, <b>sh</b> → ś, <b>.t .d .n .s .r .m .h</b> → ṭ ḍ ṇ ṣ ṛ ṁ ḥ (<b>n\'y</b> untuk n + y), atau pakai tombol huruf di atas. ',
    '<p class="cat hanya-maju"><span class="cat-ilmiah">Ejaan ilmiah Sanskerta (IAST): <b>e</b> dan <b>o</b> seperti biasa, <b>ĕ</b> = pĕpĕt.</span>'
    '<span class="cat-sehari">Ejaan sehari-hari: <b>e</b> = pĕpĕt, <b>.e</b> atau <b>é</b> = e, <b>sy</b> = ś.</span> '
    'Ketikan mudah: <b>aa</b> → ā, <b>.t</b> → ṭ, <b>.s</b> → ṣ, <span class="cat-ilmiah"><b>sh</b> → ś, </span><b>ng</b> → ṅ, <b>ny</b> → ñ, dan lainnya (<button type="button" class="lihat-pintasan" data-pintasan>lihat semua pintasan</button>), atau pakai tombol huruf di atas. ')
rep('<p class="cat hanya-balik">Tempel tulisan aksara Pallawa yang disalin dari situs ini (atau teks aksara Kawi). Hasilnya memakai ejaan ilmiah (ā, ṅ, ś, dan seterusnya).</p>',
    '<p class="cat hanya-balik">Tempel tulisan aksara Pallawa yang disalin dari situs ini (atau teks aksara Kawi). Hasilnya mengikuti ejaan yang dipilih: Sanskerta (ĕ untuk pĕpĕt) atau sehari-hari (e untuk pĕpĕt, é untuk e).</p>')
rep("  $('m-spasi').addEventListener('click', () => setSpasi(true));",
    """  $('m-spasi').addEventListener('click', () => setSpasi(true));
  // Pilihan ejaan Latin: Sanskerta/ilmiah (bawaan) atau sehari-hari (e = pĕpĕt); kutipan prasasti selalu dibaca ilmiah
  const tombolEjaan = [...document.querySelectorAll('#ejaan button')];
  const setEjaan = e => {
    window.AksaraPallawa.aturEjaan(e); simpan('ejaan', window.AksaraPallawa.ejaan);
    document.documentElement.dataset.ejaan = window.AksaraPallawa.ejaan;
    tombolEjaan.forEach(b => b.setAttribute('aria-pressed', b.dataset.ejaan === window.AksaraPallawa.ejaan));
    tulis(); window.editorAksara?.segarkan?.();
  };
  tombolEjaan.forEach(b => b.addEventListener('click', () => { setEjaan(b.dataset.ejaan); window.lacak?.('ejaan', { ejaan: b.dataset.ejaan }); }));
  window.pilihEjaan = e => { if (e !== window.AksaraPallawa.ejaan) setEjaan(e); };
  setEjaan(ambil('ejaan') === 'sehari' ? 'sehari' : 'ilmiah');""")
s = s.replace('</body>', ketik.dialog() + '\n' + ketik.skrip('#latin, #g-src') + '\n</body>', 1) if s.count('</body>') == 1 else s
assert s.count('</body>') == 1, s.count('</body>')
import motif
s = motif.pasang(s, 'pallawa', '#26202f')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

# Tautan ke halaman Belajar
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<a href="#tanya">Tanya jawab</a><a class="ganti-basa"', '<a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa"')
rep('Klik huruf untuk menambahkannya ke kotak Latin.</p>', 'Klik huruf untuk menambahkannya ke kotak Latin.</p>' + '\n    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">5 pelajaran aksara Pallawa</a>, lengkap dengan latihan.</p>')
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
print('selesai', len(s))

s = s.replace('Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya. Jadikan gambar saja:', 'Di WhatsApp atau Instagram, teks yang disalin tampil sebagai aksara Kawi. Agar tetap berbentuk Pallawa, jadikan gambar:', 1)
s = s.replace('.lead{max-width:44ch;margin:20px 0 0;font-size:17px;color:var(--soft)}', '.lead{max-width:44ch;margin:20px 0 0;font-size:17px;color:var(--soft)}.lead a{color:var(--aksen)}', 1)
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
