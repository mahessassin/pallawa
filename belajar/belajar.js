/* Belajar Pallawa · skrip bersama untuk halaman pelajaran
   Butuh ../transliterasi.js (window.AksaraPallawa). */
(() => {
  const A = window.AksaraPallawa;
  const SWARA_SET = new Set([A.A]);
  // Opsi alih aksara untuk satu contoh: data-tanpa-spasi = tanpa spasi
  const opsi = el => ({ spasi: !el.hasAttribute('data-tanpa-spasi'), pasangan: true, ejaan: 'ilmiah' });

  // Contoh kata: <span class="kata" data-w="buah" data-sorot="swara"><i>bu<mark>a</mark>h</i></span>
  // Aksaranya dibuat oleh mesin alih aksara yang sama dengan alatnya, huruf yang dibahas diberi tanda.
  const SOROT = { swara: c => SWARA_SET.has(c) };
  document.querySelectorAll('.kata[data-w]').forEach(el => {
    const aks = A.alihAksara(el.dataset.w, opsi(el));
    // data-sorot="swara" untuk semua swara, atau aksara tertentu, misalnya data-sorot="ꦶ"
    const cocok = SOROT[el.dataset.sorot] || (el.dataset.sorot ? c => el.dataset.sorot.includes(c) : () => false);
    const s = document.createElement('span');
    s.className = 'aks'; s.lang = 'sa-Kawi';
    // Kelompokkan aksara dasar dengan sandhangan dan pasangan yang menempel
    // agar penanda tidak memutus bentuk hurufnya
    const gugus = aks.match(/\u{11F02}?[\u{11F04}-\u{11F33}](?:\u{11F42}[\u{11F12}-\u{11F33}]|[\u{11F00}\u{11F01}\u{11F03}\u{11F34}-\u{11F41}])*|[\s\S]/gu) || [];
    for (const g of gugus) {
      if ([...g].some(cocok)) { const m = document.createElement('mark'); m.textContent = g; s.append(m); }
      else s.append(g);
    }
    el.prepend(s);
  });

  // <span data-aks="pasangan"></span> → aksaranya diisi oleh mesin alih aksara
  document.querySelectorAll('[data-aks]').forEach(el => { el.textContent = A.alihAksara(el.dataset.aks, opsi(el)); el.lang = 'sa-Kawi'; });

  // ---------- Latihan pilihan ganda ----------
  // buat() mengembalikan { soal: Node|string, ket, pilihan: [{ isi, benar, aks }] }
  const acak = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  window.latihan = (wadah, { jumlah = 10, buat }) => {
    const $ = s => wadah.querySelector(s);
    let no = 0, skor = 0, terakhir = null;
    const skorEl = $('.skor');
    const tulisSkor = () => { skorEl.innerHTML = `Soal <b>${Math.min(no + 1, jumlah)}</b> dari ${jumlah} · benar <b>${skor}</b>`; };
    const isi = $('.isi-latihan');
    const mulai = () => { no = 0; skor = 0; soal(); };
    const soal = () => {
      let s; do { s = buat(); } while (jumlah > 1 && s.kunci === terakhir);
      terakhir = s.kunci;
      tulisSkor();
      isi.innerHTML = '';
      const tampil = document.createElement('div'); tampil.className = 'soal'; tampil.innerHTML = s.soal;
      const ket = document.createElement('p'); ket.className = 'soal-ket'; ket.textContent = s.ket;
      const pil = document.createElement('div'); pil.className = 'pilihan'; pil.setAttribute('role', 'group'); pil.setAttribute('aria-label', 'Pilihan jawaban');
      const umpan = document.createElement('p'); umpan.className = 'umpan'; umpan.setAttribute('role', 'status');
      const bawah = document.createElement('div'); bawah.className = 'latihan-bawah';
      s.pilihan.forEach(p => {
        const b = document.createElement('button'); b.type = 'button';
        if (p.aks) { b.className = 'aks'; b.lang = 'sa-Kawi'; }
        b.innerHTML = p.isi; if (p.label) b.setAttribute('aria-label', p.label);
        b.addEventListener('click', () => {
          pil.querySelectorAll('button').forEach(x => { x.disabled = true; });
          const benar = s.pilihan.find(x => x.benar);
          if (p.benar) { skor++; b.classList.add('benar'); umpan.className = 'umpan benar'; umpan.textContent = s.pujian || 'Benar!'; }
          else {
            b.classList.add('salah'); umpan.className = 'umpan salah';
            umpan.textContent = s.koreksi || 'Belum tepat.';
            pil.querySelectorAll('button')[s.pilihan.indexOf(benar)].classList.add('benar');
          }
          tulisSkor();
          const lanjut = document.createElement('button'); lanjut.type = 'button'; lanjut.className = 'utama';
          lanjut.textContent = no + 1 < jumlah ? 'Soal berikutnya' : 'Lihat hasil';
          lanjut.addEventListener('click', () => { no++; no < jumlah ? soal() : hasil(); });
          bawah.replaceChildren(lanjut); lanjut.focus();
        });
        pil.append(b);
      });
      isi.append(tampil, ket, pil, umpan, bawah);
    };
    const hasil = () => {
      skorEl.textContent = 'Selesai';
      const pesan = skor === jumlah ? 'Sempurna! Kamu sudah hafal.' : skor >= jumlah * .7 ? 'Bagus! Sedikit lagi hafal semua.' : 'Tidak apa-apa. Lihat lagi tabel di atas, lalu coba sekali lagi.';
      isi.innerHTML = `<div class="selesai"><div class="angka">${skor}/${jumlah}</div><p>${pesan}</p></div>`;
      const ulang = document.createElement('button'); ulang.type = 'button'; ulang.className = 'utama'; ulang.textContent = 'Ulangi latihan';
      ulang.addEventListener('click', mulai);
      const b = document.createElement('div'); b.className = 'latihan-bawah'; b.append(ulang);
      isi.append(b);
      window.lacak?.('latihan_selesai', { latihan: wadah.id, skor, jumlah });
    };
    window.latihan.acak = acak;
    mulai();
  };
  window.latihan.acak = acak;

  // Tombol Saweria melayang: muncul setelah halaman digulir
  {
    const t = document.createElement('a');
    t.className = 'traktir'; t.href = 'https://saweria.co/terusin'; t.target = '_blank'; t.rel = 'noopener';
    t.setAttribute('aria-label', 'Jika tool ini bermanfaat, silakan donasi seikhlasnya di Saweria (tab baru)');
    t.innerHTML = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 14h2a2 2 0 1 0 0-4h-3c-.6 0-1.1.2-1.4.6L3 16"/><path d="m7 20 1.6-1.4c.3-.4.8-.6 1.4-.6h4c1.1 0 2.1-.4 2.8-1.2l4.6-4.4a2 2 0 0 0-2.75-2.91l-4.2 3.9"/><path d="m2 15 6 6"/><path d="M19.5 8.5c.7-.7 1.5-1.6 1.5-2.7A2.73 2.73 0 0 0 16 4a2.78 2.78 0 0 0-5 1.8c0 1.2.8 2 1.5 2.8L16 12Z"/></svg><span>Jika tool ini bermanfaat,<br>silakan donasi seikhlasnya.</span>';
    document.body.append(t);
    // Halaman aplikasi (body.app, misalnya Dokumen) tidak menggulir jendela: tombol langsung tampil
    const app = document.body.classList.contains('app');
    const cek = () => t.classList.toggle('tampil', (app || scrollY > 320) && !document.body.classList.contains('ada-izin'));
    addEventListener('scroll', cek, { passive: true }); cek();
    t.addEventListener('click', () => window.lacak?.('saweria_klik', { tempat: 'melayang', halaman: location.pathname }));
  }

  // ---------- Google Analytics (alat bersama /alat/analitik.js) ----------
  if (!window.__analitik) { const sc = document.createElement('script'); sc.src = '/alat/analitik.js'; sc.async = false; document.head.append(sc); }
})();

window.__A = window.AksaraPallawa; window.__LANG = 'sa-Kawi'; window.__OPSI = { pasangan: true, ejaan: 'ilmiah' };
// ---------- Perangkat latihan bersama (window.kit) ----------
// Isi pelajaran cukup memanggil kit.huruf / kit.kata / kit.arti / kit.tanya dengan daftar soal.
(() => {
  const A = window.__A, LANG = window.__LANG, OPSI = window.__OPSI || {};
  const acak = window.latihan.acak, pilih = a => a[Math.floor(Math.random() * a.length)];
  const aks = w => A.alihAksara(w, { spasi: true, ...OPSI });
  const sa = (t, w) => `<span class="aks${/\s/.test(w || '') ? ' panjang' : ''}" lang="${LANG}">${t}</span>`;
  const arti = a => a ? ` (${a})` : '';
  // Pengecoh kata: ubah(w) dipanggil berulang sampai ada 3 tulisan aksara yang berbeda
  const pengecoh = (w, ubah) => {
    const set = new Map([[aks(w), w]]);
    for (let i = 0; set.size < 4 && i < 120; i++) { const x = ubah(w); if (x && x !== w && !set.has(aks(x))) set.set(aks(x), x); }
    return [...set.values()].slice(1);
  };
  // ubah bawaan: ganti satu vokal
  const ubahVokal = (V = ['a', 'i', 'u', 'e', 'o']) => w => {
    const re = new RegExp('[' + V.join('') + ']', 'g'), v = [...w.matchAll(re)]; if (!v.length) return w;
    const m = pilih(v); return w.slice(0, m.index) + pilih(V.filter(x => x !== m[0])) + w.slice(m.index + 1);
  };
  // ubah dengan pola: bagian yang cocok diganti salah satu alternatif
  const ubahPola = (re, alt, cadangan = ubahVokal()) => w => {
    const pos = [...w.matchAll(new RegExp(re.source, 'g'))];
    if (pos.length && Math.random() < .7) { const p = pilih(pos); return w.slice(0, p.index) + pilih(alt.filter(x => x !== p[0])) + w.slice(p.index + p[0].length); }
    return cadangan(w);
  };
  // Huruf: daftar [latin, aksara?, keterangan?]; mode 'kenal' (aksara → latin) atau 'cari' (latin → aksara)
  const huruf = (el, daftar, { mode = 'kenal', jumlah = 10, ket } = {}) => latihan(el, {
    jumlah, buat: () => {
      const d = daftar.map(x => Array.isArray(x) ? x : [x]), b = pilih(d), l = b[0], t = b[1] || aks(l);
      const lain = acak(d.filter(x => x[0] !== l && (x[1] || aks(x[0])) !== t)).slice(0, 3);
      const semua = acak([b, ...lain]), tk = x => x[1] || aks(x[0]);
      return mode === 'kenal' ? {
        kunci: l, soal: sa(t), ket: ket || 'Huruf ini dibaca…',
        pilihan: semua.map(x => ({ isi: `<i>${x[0]}</i>`, benar: x === b })),
        pujian: `Benar! ${t} dibaca ${l}${arti(b[2])}.`, koreksi: `Belum tepat. ${t} dibaca ${l}${arti(b[2])}.`
      } : {
        kunci: l, soal: `<span class="lat">${l}</span>`, ket: ket || `Mana tulisan ${l}?`,
        pilihan: semua.map(x => ({ isi: tk(x), aks: true, benar: x === b, label: x[0] })),
        pujian: `Benar! ${l} ditulis ${t}.`, koreksi: `Belum tepat. ${l} ditulis ${t}.`
      };
    }
  });
  // Kata: daftar [kata, arti?]; mode 'baca' (aksara → latin) atau 'tulis' (latin → aksara)
  const kata = (el, daftar, { mode = 'baca', jumlah = 8, ubah = ubahVokal() } = {}) => latihan(el, {
    jumlah, buat: () => {
      const k = pilih(daftar.map(x => Array.isArray(x) ? x : [x])), w = k[0], salah = pengecoh(w, ubah);
      return mode === 'baca' ? {
        kunci: w, soal: sa(aks(w), w), ket: /\s/.test(w) ? 'Tulisan ini dibaca…' : 'Kata ini dibaca…',
        pilihan: acak([w, ...salah]).map(x => ({ isi: `<i>${x}</i>`, benar: x === w })),
        pujian: `Benar! Dibaca ${w}${arti(k[1])}.`, koreksi: `Belum tepat. Dibaca ${w}${arti(k[1])}.`
      } : {
        kunci: w, soal: `<span class="lat">${w}</span>`, ket: `Mana tulisan ${w}?`,
        pilihan: acak([w, ...salah]).map(x => ({ isi: aks(x), aks: true, benar: x === w, label: x })),
        pujian: `Benar! ${w} ditulis ${aks(w)}.`, koreksi: `Belum tepat. ${w} ditulis ${aks(w)}.`
      };
    }
  });
  // Arti: daftar [frasa, arti]
  const artiL = (el, daftar, { jumlah = 5 } = {}) => latihan(el, {
    jumlah, buat: () => {
      const b = pilih(daftar), lain = acak(daftar.filter(x => x !== b)).slice(0, 3);
      return {
        kunci: b[0], soal: sa(aks(b[0]), b[0]), ket: `Dibaca ${b[0]}. Apa artinya?`,
        pilihan: acak([b, ...lain]).map(x => ({ isi: x[1], benar: x === b })),
        pujian: `Benar! ${b[0]} berarti ${b[1]}.`, koreksi: `Belum tepat. ${b[0]} berarti ${b[1]}.`
      };
    }
  });
  // Tanya bebas: daftar [soal-latin, jawaban, pilihan-lain[], penjelasan?]; soal ditampilkan dalam aksara bila aksara: true
  const tanya = (el, daftar, { jumlah = 8, ket = '', aksara = true } = {}) => latihan(el, {
    jumlah, buat: () => {
      const [w, j, lain, jelas] = pilih(daftar);
      return {
        kunci: w, soal: aksara ? sa(aks(w), w) : `<span class="lat">${w}</span>`, ket: typeof ket === 'function' ? ket(w) : ket,
        pilihan: acak([j, ...acak(lain).slice(0, 3)]).map(x => ({ isi: x, benar: x === j })),
        pujian: `Benar! ${jelas || j}.`, koreksi: `Belum tepat. ${jelas || 'Jawabannya ' + j}.`
      };
    }
  });
  window.kit = { aks, acak, pilih, sa, pengecoh, ubahVokal, ubahPola, huruf, kata, arti: artiL, tanya };
})();

// Menu atas: Belajar ▾ dan tombol ☰ di ponsel
(() => {
  const nav = document.querySelector('nav.atas'); if (!nav || !nav.querySelector('.burger')) return;
  const burger = nav.querySelector('.burger'), turun = nav.querySelector('.buka-turun');
  const tutup = () => { nav.classList.remove('terbuka'); burger.setAttribute('aria-expanded', 'false'); burger.setAttribute('aria-label', 'Buka menu'); turun?.setAttribute('aria-expanded', 'false'); };
  burger.addEventListener('click', () => { const b = !nav.classList.contains('terbuka'); tutup(); if (b) { nav.style.setProperty('--atas-panel', Math.round(nav.getBoundingClientRect().bottom + 8) + 'px'); nav.classList.add('terbuka'); burger.setAttribute('aria-expanded', 'true'); burger.setAttribute('aria-label', 'Tutup menu'); } });
  turun?.addEventListener('click', () => turun.setAttribute('aria-expanded', turun.getAttribute('aria-expanded') !== 'true'));
  nav.addEventListener('click', e => { if (e.target.closest('a')) tutup(); });
  document.addEventListener('click', e => { if (!nav.contains(e.target)) tutup(); });
  addEventListener('scroll', () => { if (nav.classList.contains('terbuka')) tutup(); }, { passive: true });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && (nav.classList.contains('terbuka') || turun?.getAttribute('aria-expanded') === 'true')) { tutup(); (nav.classList.contains('terbuka') ? burger : turun)?.focus(); } });
})();

// Tautan "Ada huruf atau ejaan yang keliru?" (alat bersama)
{ const s = document.createElement('script'); s.src = '/alat/lapor.js'; s.defer = true; document.head.append(s); }
