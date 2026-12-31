"""Pemeriksa materi website. Jalankan: python3 website/periksa.py  -> harus berakhir dengan LOLOS."""
import json,re,sys,pathlib,datetime
D=pathlib.Path(__file__).parent;salah=[]
j=json.loads((D/'materi.json').read_text('utf-8'));dasar=json.loads((D/'dasar.json').read_text('utf-8'))
def teks(s,m,w):
    if not isinstance(s,str) or not s.strip():salah.append(f'{w}: kosong');return False
    if re.search(r'[<>\x00-\x1f]',s):salah.append(f'{w}: ada karakter terlarang');return False
    if len(s)>m:salah.append(f'{w}: {len(s)} huruf, maksimal {m}');return False
    return True
def baris(a,lo,hi,n,w):
    if not isinstance(a,list) or not lo<=len(a)<=hi:salah.append(f'{w}: jumlah harus {lo}-{hi}');return
    for i,r in enumerate(a):
        if not teks(r,300,f'{w}[{i}]'):continue
        p=r.split('|')
        if len(p)!=n or any(not x.strip() for x in p):salah.append(f'{w}[{i}]: harus {n} bagian dipisah |');continue
        if n==6:
            if p[4] not in('0','1','2'):salah.append(f'{w}[{i}]: nomor jawaban harus 0, 1, atau 2')
            if len({x.strip().lower() for x in p[1:4]})<3:salah.append(f'{w}[{i}]: pilihan kembar')
low=lambda s:s.strip().lower()
tgl=[];tema={low(x) for x in dasar['tema']};kata={low(x) for x in dasar['kata']};pel={low(x) for x in dasar['pelajaran']};gram={low(x) for x in dasar['grammar']}
for i,h in enumerate(j['hari']):
    w=str(h.get('tanggal',i));datetime.date.fromisoformat(w);tgl.append(w)
    if teks(h.get('tema'),40,w+' tema'):
        if low(h['tema']) in tema:salah.append(f'{w}: tema sudah pernah dipakai')
        tema.add(low(h['tema']))
    if teks(h.get('ikon'),8,w+' ikon') and re.search(r'[&"\'a-zA-Z]',h['ikon']):salah.append(w+' ikon harus emoji')
    baris(h.get('kosakata'),8,8,3,w+' kosakata')
    ar=[]
    for r in h.get('kosakata') or []:
        k=low(r.split('|')[0]);ar.append(low(r.split('|')[1]) if '|' in r else '')
        if k in kata:salah.append(f'{w}: kata "{k}" sudah pernah dipakai')
        kata.add(k)
    if len(set(ar))<len(ar):salah.append(w+': arti kosakata ada yang kembar')
    g=h.get('grammar') or [None]*3;teks(g[0],60,w+' grammar judul');teks(g[1],400,w+' grammar isi');baris(g[2],2,3,2,w+' grammar contoh')
    if isinstance(g[0],str):
        if low(g[0]) in gram:salah.append(w+': judul grammar sudah pernah dipakai')
        gram.add(low(g[0]))
    baris(h.get('dialog'),4,8,3,w+' dialog');baris(h.get('kuis'),3,5,6,w+' kuis')
    if len({r.split('|')[0] for r in h.get('dialog') or []})!=2:salah.append(w+': dialog harus 2 tokoh')
    p=h.get('pelajaran') or [None]*5
    if len(p)!=5:salah.append(w+': pelajaran harus 5 bagian');p=(p+[None]*5)[:5]
    teks(p[0],80,w+' pelajaran judul');teks(p[2],500,w+' pelajaran isi');baris(p[3],2,4,2,w+' pelajaran contoh');baris(p[4],3,5,6,w+' pelajaran latihan')
    if p[1] not in('Beginner','Elementary','Intermediate'):salah.append(w+': level salah')
    if isinstance(p[0],str):
        if low(p[0]) in pel:salah.append(w+': judul pelajaran sudah pernah dipakai')
        pel.add(low(p[0]))
    s=h.get('suasana') or {}
    if s.get('palet') not in('hijau','laut','ungu','bata','mawar','hutan','malam','kopi'):salah.append(w+': palet salah')
    if s.get('game') not in('susun','memori','balap','tebak'):salah.append(w+': game salah')
    teks(s.get('judul'),70,w+' suasana judul');teks(s.get('kalimat'),180,w+' suasana kalimat')
if tgl!=sorted(set(tgl)):salah.append('tanggal harus urut dan tidak kembar')
for a,b in zip(j['hari'],j['hari'][1:]):
    if a['suasana'].get('palet')==b['suasana'].get('palet'):salah.append(b['tanggal']+': palet sama dengan hari sebelumnya')
print('\n'.join(salah) if salah else f'LOLOS: {len(tgl)} hari, terakhir {tgl[-1]}');sys.exit(bool(salah))
