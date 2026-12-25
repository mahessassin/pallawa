# Bangun ~/alih-aksara-pallawa/dokumen/index.html dari halaman Dokumen Kawi.
# Struktur aksaranya sama (kode Unicode Kawi), hanya font, warna, teks, dan kunci penyimpanan yang berbeda.
import os, re, shutil
DIR = os.path.dirname(os.path.abspath(__file__))
KAWI = os.path.join(DIR, '..', '..', 'alih-aksara-kawi', 'dokumen')
TUJUAN = os.path.join(DIR, '..', 'dokumen', 'index.html')
s = open(os.path.join(KAWI, 'index.html'), encoding='utf-8').read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Aksara Pallawa: Tulis dalam Latin, Jadi Aksara Pallawa, Sisipkan Gambar, lalu Cetak</title>')
rep('content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar.',
    'content="Buat dokumen dalam aksara Pallawa, aksara prasasti Yupa Kutai dan Tarumanagara, langsung di browser. Ketik huruf Latin dengan ejaan Sanskerta (IAST) atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan bertumpuk.')
s = s.replace('https://aksara.terus.in/kawi/', 'https://aksara.terus.in/pallawa/')
rep('<meta property="og:title" content="Dokumen aksara Kawi">', '<meta property="og:title" content="Dokumen aksara Pallawa">')
rep('jadi dokumen beraksara Kawi.', 'jadi dokumen beraksara Pallawa.')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#ebe7ee" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#17141c" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2"', '<link rel="preload" href="../fonts/Yupa-Regular.woff2"')
# Satu nama keluarga, dua berkas: Yupa untuk huruf dan tanda, Noto Sans Kawi untuk angka dan tanda hiasan
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Kawi';src:url('../fonts/Yupa-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:125%;unicode-range:U+25CC,U+11F00-11F44}\n"
    "@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+11F45-11F5F}")
s = s.replace("'Aksara Kawi','Noto Sans Kawi',sans-serif", "'Aksara Kawi',sans-serif")
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#ebe7ee,#17141c);--g1:light-dark(#bfb2d0,#5a4c70);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#5b3f8c,#c4aef0);--aksen-ink:light-dark(#ffffff,#160f22);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#f7f5f9,#121016);--card:light-dark(#fdfcfe,#1b1820);--ink:light-dark(#26202f,#ece6f3);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#6b6276,#b0a6bd);--line:light-dark(#e4dfea,#352f3f);--hover:light-dark(#efeaf4,#26212e);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#26202f,#efe9f6);')]:
    rep(a, b)
s = re.sub(r'(\.hasil\{overflow:auto;background:)light-dark\([^)]*\)', r'\1light-dark(#e9e5ee,#0c0a10)', s, count=1)
s = s.replace('#2a1d16', '#26202f').replace('#c98a66', '#8d74b8').replace('#d9bba8', '#cdc3db').replace('#f6ede6', '#f1edf6').replace('#55443a', '#4f4659').replace('#b9a395', '#b3a9c2')

# ---------- Teks ----------
rep('"name": "Dokumen aksara Kawi",', '"name": "Dokumen aksara Pallawa",')
rep('"description": "Buat dokumen dalam aksara Kawi (aksara Jawa Kuno):', '"description": "Buat dokumen dalam aksara Pallawa (aksara prasasti Yupa dan Tarumanagara, ditulis dengan kode Unicode Kawi):')
rep('"name": "Alih aksara Kawi"', '"name": "Alih aksara Pallawa"')
rep('title="Kembali ke Alih aksara Kawi"><span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>',
    'title="Kembali ke Alih aksara Pallawa"><span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Pallawa</h1>')
rep('<span class="cat-ilmiah">Ejaan ilmiah: <b>e</b> = taling, <b>ĕ</b> = pĕpĕt.</span><span class="cat-sehari">Ejaan sehari-hari: <b>e</b> = pĕpĕt, <b>.e</b> atau <b>é</b> = taling.</span>',
    '<span class="cat-ilmiah">Ejaan Sanskerta (IAST): <b>e</b> = e, <b>ĕ</b> = pĕpĕt.</span><span class="cat-sehari">Ejaan sehari-hari: <b>e</b> = pĕpĕt, <b>.e</b> atau <b>é</b> = e.</span>')
rep(' Ketik <b>{</b> dan <b>}</b> untuk pilin <span class="aks">𑽎 𑽏</span>.', '')
rep('aria-label="Hasil dalam aksara Kawi"', 'aria-label="Hasil dalam aksara Pallawa"')
s = s.replace('lang="kaw-Kawi"', 'lang="sa-Kawi"').replace("lang = 'kaw-Kawi'", "lang = 'sa-Kawi'").replace('lang="kaw-Latn"', 'lang="sa-Latn"')
rep('placeholder="Misalnya: situs aksara Kawi"', 'placeholder="Misalnya: situs aksara Pallawa"')
rep('Hasilnya langsung tampil dalam aksara Kawi di kertas.', 'Hasilnya langsung tampil dalam aksara Pallawa di kertas.')
rep('<li>Pilih ejaan di atas kolom Tulis. <b>Ejaan ilmiah</b> Jawa Kuno: <b>e</b> (atau é, ê) dibaca taling, <b>ĕ</b> dibaca pĕpĕt. <b>Sehari-hari</b>, seperti ejaan Indonesia dan Jawa modern: <b>e</b> dibaca pĕpĕt, <b>é</b> (atau è) dibaca taling. Pada keduanya <b>o</b> ditulis dengan taling tarung. Ejaan disimpan per dokumen; dokumen lama tetap memakai ejaan ilmiah.</li>',
    '<li>Pilih ejaan di atas kolom Tulis. <b>Sanskerta</b> (IAST, bawaan), seperti dalam terjemahan prasasti: <b>e</b> (atau é, ê) dibaca e, <b>ĕ</b> dibaca pĕpĕt. <b>Sehari-hari</b>, seperti ejaan Indonesia: <b>e</b> dibaca pĕpĕt, <b>é</b> (atau è) dibaca e. Ejaan disimpan per dokumen.</li>')
rep('<li>Pasangan, layar (r sebelum konsonan), cĕcak, dan wignyan ditulis otomatis: <i>dharma</i> → <span class="aks" data-aks="dharma"></span>.</li>',
    '<li>Pasangan bertumpuk, anusvara, dan visarga ditulis otomatis. Berbeda dengan Kawi, r sebelum konsonan ditulis dengan ra dan pasangan, bukan layar: <i>dharma</i> → <span class="aks" data-aks="dharma"></span>.</li>')
rep('Angka otomatis ditulis dengan angka Kawi: 1948', 'Angka ditulis dengan bentuk angka Kawi, karena angka Pallawa belum diketahui pasti: 1948')
rep('seperti di prasasti dan lontar,', 'seperti di prasasti,')
rep('Nomornya otomatis ditulis dengan angka Kawi,', 'Nomornya otomatis ditulis dengan angka bentuk Kawi,')
rep('menyalin teksnya dalam aksara Kawi (Unicode). Aksara Kawi baru masuk Unicode pada 2022, jadi agar tampil benar di Word pasang dulu font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Kawi" target="_blank" rel="noopener">Noto Sans Kawi</a>.',
    'menyalin teksnya dengan kode Unicode Kawi, karena aksara Pallawa belum ada di Unicode. Di Word, pasang font <a href="../fonts/Yupa-Regular.ttf" download>Yupa</a> agar tampil sebagai Pallawa; dengan font Kawi lain, teksnya tampil sebagai aksara Kawi.')
rep('Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.',
    'Ini contoh dokumen dalam aksara Pallawa. Tulis dengan huruf Latin, aksaranya langsung muncul. Śrīmataḥ śrī-narendrasya kuṇḍuṅgasya mahātmanaḥ.')
rep("{ id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },", "{ id: idBaru(), jenis: 'judul', teks: 'Svasti' },")
rep("{ id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },", "{ id: idBaru(), jenis: 'paragraf', teks: 'Vikkrāntasyāvanipateḥ śrīmataḥ pūrṇṇavarmmaṇaḥ, tārumanagarendrasya viṣṇor iva padadvayam.' },")
rep('title="Ejaan ilmiah Jawa Kuno: e = taling, ĕ = pĕpĕt">Ejaan ilmiah</button>', 'title="Ejaan ilmiah Sanskerta (IAST): e = e, ĕ = pĕpĕt">Sanskerta</button>')
rep('title="Seperti ejaan Indonesia dan Jawa modern: e = pĕpĕt, é = taling">Sehari-hari</button>', 'title="Seperti ejaan Indonesia: e = pĕpĕt, é = e">Sehari-hari</button>')
# Penyimpanan terpisah dari Kawi
rep("indexedDB.open('aksara-kawi-dokumen', 1)", "indexedDB.open('aksara-pallawa-dokumen', 1)")
s = s.replace("'dokumen-kawi-terakhir'", "'dokumen-pallawa-terakhir'").replace("'aksk-ejaan'", "'akspl-ejaan'")
rep("localStorage.getItem('akspl-ejaan') === 'ilmiah' ? 'ilmiah' : 'sehari'; } catch (e) { return 'sehari'; }",
    "localStorage.getItem('akspl-ejaan') === 'sehari' ? 'sehari' : 'ilmiah'; } catch (e) { return 'ilmiah'; }")
s = s.replace("'dokumen-aksara-kawi'", "'dokumen-aksara-pallawa'").replace("'.aksara-kawi.json'", "'.aksara-pallawa.json'").replace("+ '.aksara-kawi'", "+ '.aksara-pallawa'")
rep(r"\.aksara-kawi\.(json|txt)$", r"\.aksara-pallawa\.(json|txt)$")
rep("{ description: 'Dokumen aksara Kawi',", "{ description: 'Dokumen aksara Pallawa',")
rep("'Berkas ini bukan dokumen aksara Kawi yang dikenali.'", "'Berkas ini bukan dokumen aksara Pallawa yang dikenali.'")
rep("'Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.'", "'Teks aksara disalin (kode Kawi). Di Word, pakai font Yupa agar tampil sebagai Pallawa.'")
rep("(dok.judul || 'Dokumen aksara Kawi')", "(dok.judul || 'Dokumen aksara Pallawa')")
s = s.replace('window.AksaraKawi', 'window.AksaraPallawa')
assert 'aksara Kawi' not in s.replace('aksara Kawi,', '').replace('sebagai aksara Kawi', ''), [m.start() for m in re.finditer('aksara Kawi', s)]
open(TUJUAN, 'w', encoding='utf-8').write(s)

# fitur.js dan sw.js: salin, lalu ganti nama cache dan font
for f in ['fitur.js', 'sw.js']:
    t = open(os.path.join(KAWI, f), encoding='utf-8').read()
    t = t.replace('NotoSansKawi-VF.woff2', 'Yupa-Regular.woff2', 1) if f == 'sw.js' else t
    t = t.replace('aksara-kawi', 'aksara-pallawa').replace('dokumen-kawi', 'dokumen-pallawa').replace('/kawi/', '/pallawa/')
    open(os.path.join(DIR, '..', 'dokumen', f), 'w', encoding='utf-8').write(t)
import versi
versi.pasang()
print('selesai', len(s))
