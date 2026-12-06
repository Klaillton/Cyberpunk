#!/usr/bin/env python3
"""
verificar_consistencia.py - checagem de consistência da campanha Cyberpunk RED.

Uso (na raiz do repo, branch feature/linha-estavel):
    python3 scripts/verificar_consistencia.py            # tudo
    python3 scripts/verificar_consistencia.py --fichas   # só fichas
    python3 scripts/verificar_consistencia.py --estado   # só contadores/estado

Só lê arquivos. Não altera nada. Sai com código 1 se houver FALHA.
Regras conferidas contra o livro básico (pág. PDF 80, 81) e as decisões
do jogador registradas no plano de correção.
"""
import glob, math, os, re, subprocess, sys

ROOT = os.getcwd()
FAIL, WARN = [], []


def rd(p):
    with open(p, encoding="utf-8", errors="ignore") as f:
        return f.read().replace("\r", "")


def fail(msg): FAIL.append(msg)
def warn(msg): WARN.append(msg)


# glob no Windows devolve barra invertida; o filtro das fichas exige fichas/.
FICHAS = [f.replace("\\", "/") for f in glob.glob("fichas/*.md")
          if re.match(r"fichas/(techie|nomad|netrunner|solo|medtech|fixer|media|rockerboy) - ", f.replace("\\", "/"))]

STATS = ["INT", "REF", "DEX", "TECH", "COOL", "WILL", "LUCK", "MOVE", "BODY", "EMP"]


def parse_stats(t):
    st = {}
    # tabela vertical:  | BODY | 8 |
    for k in STATS:
        m = re.search(r"\|\s*\**%s\b[^|]*\|\s*\**(\d+)\**" % k, t)
        if m:
            st[k] = int(m.group(1))
    # tabela horizontal: cabeçalho com INT|REF|... e linha de números logo abaixo
    if "BODY" not in st or "WILL" not in st:
        m = re.search(r"\|\s*INT\s*\|[^\n]*\n\|[-| :]+\|\n\|([^\n]+)\|", t)
        if m:
            head = re.search(r"\|\s*(INT\s*\|[^\n]*)\|", t).group(1)
            names = [x.strip() for x in head.split("|")]
            vals = [x.strip().replace("*", "") for x in m.group(1).split("|")]
            for n, v in zip(names, vals):
                if n in STATS and re.fullmatch(r"\d+", v):
                    st[n] = int(v)
    return st


def declared_hp(t):
    m = re.search(r"HP Total:?\**:?\**\s*(\d+)", t)
    if m:
        return int(m.group(1))
    m = (re.search(r"\*\*HP\*\*\s*(\d+)", t)
         or re.search(r"\*\*HP\*\*[^\n|]*\|\s*\**(\d+)", t)
         or re.search(r"\|\s*\**HP\**\s*\|\s*\**(\d+)", t))
    return int(m.group(1)) if m else None


def declared_hum_emp(t):
    hum = [int(x) for x in re.findall(r"Humanidade atual\**\s*[|:]*\s*\**:?\**\s*(\d+)", t)]
    emp = [int(x) for x in re.findall(r"\*\*EMP(?: atual)?:?\**:?\**\s*(\d+)", t)]
    return hum, emp


def check_fichas():
    for f in sorted(FICHAS):
        t = rd(f)
        nome = os.path.basename(f)
        st = parse_stats(t)
        # 1. HP pela tabela do livro: 10 + 5 x ceil((BODY+WILL)/2)
        if "BODY" in st and "WILL" in st:
            esperado = 10 + 5 * math.ceil((st["BODY"] + st["WILL"]) / 2)
            hp = declared_hp(t)
            if "ryan" in nome.lower():
                # BODY efetivo = 6 base + 2 (Grafted Muscle and Bone Lace) = 8; WILL 6 -> HP 45 (livro).
                if hp is not None and hp != 45:
                    fail(f"[HP] {nome}: HP {hp} != 45 (BODY efetivo 8 com Grafted Muscle, WILL 6).")
                elif hp is None:
                    warn(f"[HP] {nome}: HP declarado não encontrado (esperado 45 com BODY efetivo 8).")
            elif hp is None:
                warn(f"[HP] {nome}: HP declarado não encontrado (esperado {esperado}).")
            elif hp != esperado:
                fail(f"[HP] {nome}: HP {hp} != {esperado} (BODY {st['BODY']}, WILL {st['WILL']}; livro pág. PDF 80).")
        else:
            warn(f"[HP] {nome}: BODY/WILL não parseados.")
        # 2. Humanidade x EMP (livro pág. PDF 81): EMP = dezena da Humanidade atual
        hum, emp = declared_hum_emp(t)
        if len(set(hum)) > 1:
            fail(f"[HUM] {nome}: Humanidade atual com valores contraditórios no mesmo arquivo: {sorted(set(hum))}.")
        if hum and emp:
            esperado_emp = hum[-1] // 10
            for e in set(emp):
                if e != esperado_emp:
                    fail(f"[EMP] {nome}: EMP {e} != dezena da Humanidade {hum[-1]} (= {esperado_emp}).")
        # 3. soma de stats (62 no Edgerunner) - aviso, pois EMP pode estar fora da tabela
        if len(st) == 10 and sum(st.values()) != 62:
            warn(f"[STATS] {nome}: soma dos 10 stats = {sum(st.values())} (livro: 62). Confirmar se intencional.")
        # 4. strings obsoletas
        if re.search(r"floor\s*\(", t):
            fail(f"[FORMULA] {nome}: usa floor(...) na fórmula de HP.")
        if re.search(r"50 − HL 44", t):
            fail(f"[STALE] {nome}: linha obsoleta 'Humanidade 6 (50 − HL 44)'.")


def check_regras():
    p = "sistema/regras_red/03_ferimentos.md"
    if os.path.exists(p):
        t = rd(p)
        if re.search(r"floor\s*\(", t):
            fail(f"[FORMULA] {p}: fórmula de HP usa floor(); o livro arredonda para cima.")
        if re.search(r"35 HP\s*→\s*limiar 18", t):
            fail(f"[EXEMPLO] {p}: exemplo '35 HP → limiar 18' obsoleto (usar 45 → 23).")
    p = "sistema/regras_red/05_cyberware.md"
    if os.path.exists(p) and re.search(r"Humanidade atual\s*≈\s*EMP", rd(p)):
        fail(f"[HUM] {p}: ainda diz 'Humanidade atual ≈ EMP × 10' (decisão: seguir o livro).")


def check_mule():
    """Decisões H-MOVE-01, H-GL-01, H-HMG-01, H-MIAC-01 (Mule)."""
    p = "fichas/vehicle - the_mule.md"
    if not os.path.exists(p):
        warn(f"{p} não encontrado."); return
    t = rd(p)
    if re.search(r"110 ?km/h", t):
        fail(f"[MULE] {p}: ainda diz 110 km/h (decisão: 130 km/h, MOVE 16).")
    if "130 km/h" not in t or not re.search(r"MOVE 16", t):
        fail(f"[MULE] {p}: falta '130 km/h' e/ou 'MOVE 16' (H-MOVE-01).")
    if re.search(r"\|\s*8d6\\?\*", t):
        fail(f"[MULE] {p}: lança-granadas ainda em 8d6 (decisão: 6d6, H-GL-01).")
    if re.search(r"MIAC-5[^\n]*\|\s*Cannon\s*\|\s*Variável", t):
        fail(f"[MULE] {p}: MIAC-5 ainda com dano 'Variável' (H-MIAC-01).")
    if not re.search(r"APFSDS[^\n]*8d6", t) or not re.search(r"HEAT[^\n]*10d6", t):
        fail(f"[MULE] {p}: falta a tabela de dados do MIAC-5 (APFSDS 8d6 / HEAT 10d6 / HEDP-R 6d6).")
    if not re.search(r"2d6 ?× ?margem", t):
        fail(f"[MULE] {p}: HMG ainda não reexpressa por Autofire (2d6 × margem; H-HMG-01).")
    p = "sistema/regras_red/09_veiculos.md"
    if os.path.exists(p) and re.search(r"~110 ?km/h", rd(p)):
        fail(f"[MULE] {p}: ainda diz ~110 km/h normal (decisão: ~130 km/h, MOVE 16).")


def _stats_com_emp(t, st):
    """Completa o EMP (base) quando a tabela horizontal não o traz."""
    if "EMP" not in st:
        m = re.search(r"Humanidade base:?\**:?\**\s*(\d+)", t)
        if m:
            st = dict(st); st["EMP"] = int(m.group(1)) // 10
    return st


def check_decisoes():
    """Decisões H-SW-01, H-PTS-01, H-IP-02, H-ECO-01, H-PDF-01, H-A10, H-GATE."""
    # --- H-SW-01: limiar = ceil(HP/2); estado = HP abaixo do limiar
    p = "sistema/regras_red/03_ferimentos.md"
    if os.path.exists(p) and re.search(r"HP atuais\s*≤\s*metade", rd(p)):
        fail(f"[SW] {p}: ainda diz 'HP atuais ≤ metade' (decisão H-SW-01: HP < limiar).")
    for f in sorted(FICHAS):
        t = rd(f); nome = os.path.basename(f)
        st = parse_stats(t)
        hp = declared_hp(t)
        if "ryan" in nome.lower():
            hp = hp or 45
        elif hp is None and "BODY" in st and "WILL" in st:
            hp = 10 + 5 * math.ceil((st["BODY"] + st["WILL"]) / 2)
        if re.search(r"(?:SW|Seriously Wounded\**)\s+em\s+\d+\s+ou menos", t):
            fail(f"[SW] {nome}: texto antigo 'SW em N ou menos' (usar 'com HP N-1 ou menos (abaixo de N)').")
        if hp:
            limiar = math.ceil(hp / 2)
            achados = [int(x) for x in re.findall(r"Seriously Wounded:?\**:?\**\s*(\d+)", t)] + \
                      [int(x) for x in re.findall(r"abaixo de (\d+)", t)]
            for n in set(achados):
                if n != limiar:
                    fail(f"[SW] {nome}: limiar {n} != {limiar} (metade de {hp}, arredondada para cima).")
            if not achados:
                warn(f"[SW] {nome}: limiar de Seriously Wounded não encontrado.")
        # --- H-PTS-01: inativas = 62 pontos + nota; ativas = nota de discrepância
        ativo = ("ryan" in nome.lower()) or ("lena_valk" in nome.lower())
        if ativo:
            if not re.search(r"Nota de criação \(discrepância\)", t):
                warn(f"[PONTOS] {nome}: falta 'Nota de criação (discrepância)' (H-PTS-01).")
            if not re.search(r"IP 029–033:\s*\+140", t):
                fail(f"[IP] {nome}: falta a nota 'IP 029–033: +140' (H-IP-03).")
        else:
            m = re.search(r"Pontos de criação:?\**:?\**\s*stats\s*(\d+)\s*/\s*65\s*·\s*pts a distribuir:?\**:?\**\s*(\d+)", t)
            full = _stats_com_emp(t, st)
            soma = sum(full.values()) if len(full) == 10 else None
            if not m:
                fail(f"[PONTOS] {nome}: falta a linha 'Pontos de criação: stats X/65 · pts a distribuir: N'.")
            else:
                x, n = int(m.group(1)), int(m.group(2))
                if x + n != 65:
                    fail(f"[PONTOS] {nome}: {x} + {n} != 65 (total comum das inativas).")
                if soma is not None and soma != x:
                    fail(f"[PONTOS] {nome}: a linha diz {x}, mas os stats somam {soma}.")
    # --- H-IP-02: IP por sessão e Δ caixa no Finalizar
    for p, pats in [("logs/sessao_resumo_template.md", [r"IP da sessão"]),
                    ("sistema/comandos_jogador.md", [r"IP da sessão", r"Δ caixa", r"Gate de consistência"]),
                    ("sistema/como_atualizar_arquivos.md", [r"IP da sessão"])]:
        if os.path.exists(p):
            t = rd(p)
            for pat in pats:
                if not re.search(pat, t):
                    fail(f"[FINALIZAR] {p}: falta '{pat}'.")
    # --- H-ECO-01
    p = "economia.md"
    if os.path.exists(p):
        t = rd(p)
        if re.search(r"1\.200[–-]3\.700", t):
            fail(f"[ECONOMIA] {p}: ainda diz '~1.200–3.700 eb' (decisão: 2.200 eb).")
        if "2.200" not in t:
            fail(f"[ECONOMIA] {p}: falta o caixa fechado de 2.200 eb (2.500 − 300).")
    # --- H-PDF-01
    try:
        tracked = subprocess.check_output(["git", "ls-files", "base/Cyberpunk Red.pdf"], text=True, stderr=subprocess.DEVNULL).strip()
        if tracked:
            fail("[PDF] base/Cyberpunk Red.pdf ainda está versionado (git rm --cached).")
    except Exception:
        warn("[PDF] git indisponível.")
    if os.path.exists(".gitignore") and "Cyberpunk Red.pdf" not in rd(".gitignore"):
        fail("[PDF] .gitignore não ignora 'base/Cyberpunk Red.pdf'.")
    # --- H-GATE / H-A10
    if not os.path.exists(".gitattributes"):
        fail("[GITATTR] .gitattributes não existe.")
    if os.path.exists("README.md"):
        for ln in rd("README.md").split("\n"):
            if "Source of Truth" in ln and "computador local" in ln:
                fail("[README] Source of Truth ainda diz 'computador local do jogador' (decisão: o repositório).")
    p = "sistema/diretrizes_ia.md"
    if os.path.exists(p):
        t = rd(p)
        if re.search(r"foram carregados e são consistentes", t):
            fail(f"[DIRETRIZES] {p}: frase de lock antiga ('foram carregados e são consistentes').")
        if re.search(r"\|\s*`board/board_campanha\.md`\s*\|\s*Alta\b", t):
            fail(f"[DIRETRIZES] {p}: board ainda com frequência 'Alta' (decisão: sob demanda).")
    ledgers = ["heat.md", "reputacao.md", "economia.md", "consequencias/consequencias_persistentes.md",
               "facoes/pack_badlands.md", "relacionamentos/mapa_relacional_geral.md",
               "relacionamentos/faccao_relacionamentos.md"]
    for p in ledgers:
        if os.path.exists(p) and "Verificado até" not in rd(p):
            warn(f"[VERIFICADO] {p}: sem o campo 'Verificado até' (T09; só marcar após conferir).")


def last_session():
    nums = [int(re.search(r"(\d{3})\.md$", f).group(1)) for f in glob.glob("logs/sessao_resumo_[0-9][0-9][0-9].md")]
    return max(nums) if nums else None


def check_estado():
    last = last_session()
    if last is None:
        warn("Nenhum sessao_resumo_NNN.md encontrado."); return
    prox = last + 1
    # contadores
    p = "sistema/instrucoes_projeto.md"
    if os.path.exists(p):
        t = rd(p)
        m = re.search(r"próximo:\s*\**(\d{3})", t)
        if m and int(m.group(1)) != prox:
            fail(f"[CONTADOR] {p}: 'próximo' = {m.group(1)}, esperado {prox:03d}.")
        m = re.search(r"sessao_resumo_(\d{3})\.md`?\s*\(último\)", t)
        if m and int(m.group(1)) != last:
            fail(f"[CONTADOR] {p}: 'último' = {m.group(1)}, esperado {last:03d}.")
    p = "README.md"
    if os.path.exists(p):
        m = re.search(r"próximo:\s*`?(\d{3})", rd(p))
        if m and int(m.group(1)) != prox:
            fail(f"[CONTADOR] {p}: 'próximo' = {m.group(1)}, esperado {prox:03d}.")
    # sessão vigente nos arquivos de estado (aviso de defasagem)
    for p, pat in [("board/board_campanha.md", r"Última atualização[^\n]*?(?:sess[aã]o\s*)?(\d{3})"),
                   ("board/arco_ativo.md", r"sessão vigente \**(\d{3})"),
                   ("sistema/dashboard_contexto.md", r"pós-(\d{3})")]:
        if os.path.exists(p):
            m = re.search(pat, rd(p), re.I)
            if m and int(m.group(1)) < last:
                fail(f"[ESTADO] {p}: referencia a sessão {m.group(1)}; a última é {last:03d}.")
    # board x context pack: o NOW local precisa concordar em termos grossos
    cp, bd = rd("logs/context_pack_atual.md") if os.path.exists("logs/context_pack_atual.md") else "", \
             rd("board/board_campanha.md") if os.path.exists("board/board_campanha.md") else ""
    if cp and bd:
        if re.search(r"debrief.{0,40}(feito|fechado)", cp, re.I) and re.search(r"debrief[^\n]{0,40}(pendente|na chegada)", bd, re.I):
            fail("[ESTADO] board diz debrief pendente/na chegada, mas o context pack diz que foi feito.")
    # event_queue x pack
    p = "event_queue.md"
    if os.path.exists(p):
        t = rd(p)
        e005 = re.search(r"\| E005 .*", t)
        if e005 and "desde ~25/06" in e005.group(0):
            fail("[EVENT_QUEUE] E005 ainda diz 'sem contato com Kaz desde ~25/06' (Ryan encontrou Kaz na sessão 032).")
        if e005 and "Resolvido" not in e005.group(0):
            fail("[EVENT_QUEUE] E005 deveria estar 'Resolvido (032)' (decisão do jogador, 21/11/2026).")
    # link quebrado simples
    for md in glob.glob("**/*.md", recursive=True):
        norm = md.replace("\\", "/")
        if norm.startswith((".git", "imagens", "base", "agent-tools", "node_modules", "mcps", "terminals", "test-results", ".grok")) or "/_backup/" in norm or norm.startswith("fichas/_backup"):
            continue
        t = re.sub(r"```.*?```", "", rd(md), flags=re.S)
        for m in re.finditer(r"\[[^\]]*\]\(([^)\s#]+)\)", t):
            tgt = m.group(1)
            if tgt.startswith(("http", "mailto:")) or "XXX" in tgt:
                continue
            full = os.path.normpath(os.path.join(os.path.dirname(md), tgt.replace("%20", " ")))
            if not os.path.exists(full):
                fail(f"[LINK] {md}: link quebrado -> {tgt}")


def check_imutaveis():
    """Resumos de sessão já escritos não podem ser alterados (sem retcon)."""
    try:
        out = subprocess.check_output(["git", "status", "--porcelain"], text=True, stderr=subprocess.DEVNULL)
    except Exception:
        warn("git indisponível: não foi possível verificar alterações em logs imutáveis."); return
    for line in out.splitlines():
        status, path = line[:2], line[3:]
        if re.match(r"logs/sessao_resumo_\d{3}\.md$", path) and "?" not in status:
            fail(f"[IMUTAVEL] {path} foi modificado. Logs de sessão não sofrem retcon.")


def main():
    args = set(sys.argv[1:])
    run_all = not args
    if run_all or "--fichas" in args:
        check_fichas(); check_regras(); check_mule(); check_decisoes()
    if run_all or "--estado" in args:
        check_estado()
    if run_all:
        check_imutaveis()
    print(f"\n=== FALHAS: {len(FAIL)} | AVISOS: {len(WARN)} ===")
    for m in FAIL: print("FALHA  ", m)
    for m in WARN: print("AVISO  ", m)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
