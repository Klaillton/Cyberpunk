#!/usr/bin/env python3
"""Copia a conversa inteira de uma sessão para logs/chats/. Não é cânone e não entra no boot.

Fonte: link de share do Grok, ou um arquivo já exportado. Sem fonte, o script para.
Não reconstrói a conversa.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

import sync_campanha as sync

REPO_ROOT = Path(__file__).resolve().parent.parent
CHATS = REPO_ROOT / "logs" / "chats"


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def share_id_from(raw: str) -> str:
    text = raw.strip().rstrip("/")
    marker = "/share/"
    if marker in text:
        return text.split(marker, 1)[1].split("?", 1)[0]
    return text


def header(sessao: str, fonte: str) -> str:
    return (
        f"# Chat da sessão {sessao}\n\n"
        "Não é cânone. Não entra no boot. Não ler ao abrir chat. "
        f"O resumo é `logs/sessao_resumo_{sessao}.md`.\n\n"
        f"- Fonte: {fonte}\n"
        f"- Exportado em: {utc_now()}\n\n"
        "---\n\n"
    )


def from_file(path: Path) -> str:
    if not path.is_file():
        raise SystemExit(f"Arquivo não encontrado: {path}")
    return path.read_text(encoding="utf-8")


def from_share(raw: str) -> tuple[str, str]:
    share_id = share_id_from(raw)
    sources = sync.load_sources()
    data = sync.fetch_share(sources["api_template"], share_id)
    messages = sync.dialogue_messages(data)
    if not messages:
        raise SystemExit("O share não trouxe mensagens.")
    parts = []
    for i, msg in enumerate(messages, start=1):
        parts.append(f"## [{i}] {msg['role']}\n\n{msg['text']}\n")
    fonte = f"share `{share_id}` · {len(messages)} mensagens"
    return fonte, "\n---\n\n".join(parts) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Arquiva a conversa da sessão em logs/chats/.")
    parser.add_argument("--sessao", required=True, help="Número NNN, como 036.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--share", help="URL ou id do share do Grok.")
    source.add_argument("--arquivo", type=Path, help="Export já gravado, copiado por inteiro.")
    parser.add_argument("--substituir", action="store_true", help="Regrava se o arquivo já existe.")
    args = parser.parse_args()

    if not args.sessao.isdigit() or len(args.sessao) != 3:
        raise SystemExit("Sessão tem de ser três dígitos, como 036.")

    if args.share:
        fonte, body = from_share(args.share)
    else:
        fonte = str(args.arquivo)
        body = from_file(args.arquivo)

    CHATS.mkdir(parents=True, exist_ok=True)
    dest = CHATS / f"sessao_{args.sessao}.md"
    if dest.exists() and not args.substituir:
        raise SystemExit(f"Já existe {dest}. Use --substituir para regravar.")

    dest.write_text(header(args.sessao, fonte) + body, encoding="utf-8", newline="\n")
    print(dest.relative_to(REPO_ROOT))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
