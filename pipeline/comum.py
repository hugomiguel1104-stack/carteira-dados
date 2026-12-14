"""Partes comuns do pipeline: pedidos HTTP com retry, leitura da config, escrita dos JSON, estado das fontes."""
import json, os, sys, time, datetime as dt
import requests

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from status import mark  # noqa: E402  (do kit do amigo: estado por fonte em raw/status.json)

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
SES = requests.Session()
SES.headers.update({'User-Agent': UA, 'Accept': 'application/json, text/plain, */*', 'Accept-Language': 'en-US,en;q=0.9'})
HOJE = dt.datetime.now(dt.timezone.utc).date()
AGORA = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')


def cfg(nome):
    return json.load(open(os.path.join(RAIZ, 'cfg', nome), encoding='utf-8'))


def get(url, hdr=None, tries=4, kind='json', timeout=30):
    ultimo = None
    for i in range(tries):
        try:
            r = SES.get(url, headers=hdr or {}, timeout=timeout)
            if r.status_code == 200:
                return r.json() if kind == 'json' else r.text
            ultimo = r.status_code
            if r.status_code == 404:
                return None
        except Exception as e:  # noqa: BLE001
            ultimo = type(e).__name__
        time.sleep(1.5 * (i + 1))
    print('falhou', url[:120], ultimo, file=sys.stderr)
    return None


def guardar(pasta, nome, obj):
    os.makedirs(pasta, exist_ok=True)
    with open(os.path.join(pasta, nome), 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, separators=(',', ':'))


def ler(pasta, nome, defeito=None):
    try:
        return json.load(open(os.path.join(pasta, nome), encoding='utf-8'))
    except Exception:  # noqa: BLE001
        return defeito


def rd(x, n=6):
    return None if x is None else float(f'%.{n}g' % x)


_SUFIXO = (('nasdaq', ''), ('nyse', ''), ('amex', ''), ('enxtam', '.AS'), ('amsterdam', '.AS'), ('xetra', '.DE'),
           ('xtra', '.DE'), ('frankfurt', '.DE'), ('enxtpa', '.PA'), ('paris', '.PA'), ('lse', '.L'), ('london', '.L'))


def _ficha_md(pasta):
    """O ficheiro <TICKER>_Ficha.md na raiz da pasta (sem data no nome), ou None."""
    for f in sorted(os.listdir(pasta)):
        if f.endswith('_Ficha.md') and f.count('_') == 1:
            return f
    return None


def _bolsa(md_path):
    """Bolsa lida do titulo da ficha: '# Ficha de Empresa — Nome (TICKER · Bolsa)'."""
    try:
        with open(md_path, encoding='utf-8') as fh:
            for linha in fh:
                if linha.startswith('#') and '·' in linha:
                    return linha.rsplit('·', 1)[1].strip(' )\n').lower()
    except Exception:  # noqa: BLE001
        pass
    return ''


def universo():
    """Empresas de cfg/universo.json, acertadas pelas pastas em fichas/.

    - Entrada sem ficha (ou com pasta que ja nao existe) e com pasta <TICKER>_Ficha.md em fichas/ -> passa a ter ficha.
    - Entrada cuja pasta de ficha nao existe e sem outra pasta -> ficha None (nao parte o passo das fichas).
    - Pasta com ficha de um ticker que nao esta no universo -> entra no grupo 'extra' (preco pelo sufixo da bolsa).
    Assim uma ficha nova aparece no portal so por existir na pasta Analise Acoes.
    """
    emp = [dict(e) for e in cfg('universo.json')['empresas']]
    base = os.path.join(RAIZ, 'fichas')
    achadas = {}
    if os.path.isdir(base):
        for d in sorted(os.listdir(base)):
            p = os.path.join(base, d)
            if d.startswith(('_', '.')) or not os.path.isdir(p):
                continue
            md = _ficha_md(p)
            if md:
                achadas[md.split('_')[0].upper()] = (d, os.path.join(p, md))
    vistos = set()
    for e in emp:
        t = e['t'].upper()
        vistos.add(t)
        existe = bool(e.get('ficha')) and os.path.isdir(os.path.join(base, e['ficha']))
        if not existe:
            e['ficha'] = achadas[t][0] if t in achadas else None
    for t, (d, md) in achadas.items():
        if t in vistos:
            continue
        b = _bolsa(md)
        suf = next((s for k, s in _SUFIXO if k in b), '')
        emp.append({'t': t, 'nome': t, 'grupo': 'extra', 'yahoo': t + suf, 'us': t if suf == '' else None,
                    'ficha': d, 'auto': True})
    return emp
