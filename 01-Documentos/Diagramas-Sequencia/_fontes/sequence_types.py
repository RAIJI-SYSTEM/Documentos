#!/usr/bin/env python3
"""Aplica os tipos de participante corretos do Mermaid em cada sequência.

- actor: pessoas e papéis humanos
- boundary: interfaces, front/BFF e gateway
- control: serviços, orquestradores e sistemas externos
- database: PostgreSQL, MongoDB e Prometheus
- collections: S3/RustFS e ECR
- queue: RabbitMQ e DLQ
"""
from __future__ import annotations

import re

PARTICIPANT_RE = re.compile(r"^(\s*)participant\s+([A-Za-z_][A-Za-z0-9_]*)\s+as\s+(.+?)\s*$")

ACTOR_WORDS = (
    "passageiro", "motorista", "usuário", "usuario", "empresa", "administrador",
    "remetente", "destinatário", "destinatario", "convidado", "membro", "owner",
    "desenvolvedor", "operação", "operacao", "dono do pedido", "chat-admin",
)

DATABASE_WORDS = ("postgresql", "mongodb", "prometheus")
COLLECTION_WORDS = ("s3 / rustfs", "s3/rustfs", "aws ecr", "registry", "ecr")
QUEUE_WORDS = ("rabbitmq", "dlx e dlq", "fila")
ENTITY_WORDS = ("preferências do bff", "preferencias do bff")
BOUNDARY_WORDS = (
    "front-pwa", "kong", "bff", "navegador", "app android",
)


def participant_type(label: str) -> str:
    text = label.lower()
    if any(word in text for word in ACTOR_WORDS):
        return "actor"
    if any(word in text for word in DATABASE_WORDS):
        return "database"
    if any(word in text for word in COLLECTION_WORDS):
        return "collections"
    if any(word in text for word in QUEUE_WORDS):
        return "queue"
    if any(word in text for word in ENTITY_WORDS):
        return "entity"
    if any(word in text for word in BOUNDARY_WORDS):
        return "boundary"
    return "control"


def apply_types(source: str) -> str:
    lines: list[str] = []
    for line in source.splitlines():
        match = PARTICIPANT_RE.match(line)
        if not match:
            lines.append(line)
            continue
        indent, node_id, label = match.groups()
        kind = participant_type(label)
        if kind == "actor":
            lines.append(f"{indent}actor {node_id} as {label}")
        else:
            lines.append(f'{indent}participant {node_id}@{{ "type": "{kind}" }} as {label}')
    return "\n".join(lines)


if __name__ == "__main__":
    import sys
    from pathlib import Path

    for path in map(Path, sys.argv[1:]):
        path.write_text(apply_types(path.read_text(encoding="utf-8")) + "\n", encoding="utf-8")
        print("tipado", path)
