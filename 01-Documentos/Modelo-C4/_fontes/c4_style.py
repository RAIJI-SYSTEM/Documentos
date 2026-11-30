#!/usr/bin/env python3
"""Aplica a notação visual C4 e os estereótipos aos fontes Mermaid.

- pessoas:      «person»
- sistema:      «system»
- containers:   «container»
- componentes:  «component»
- banco:        «database»
- fila/tópico:  «queue»
- externo:      «external system»
- código:       «aggregate», «entity», «value object», «enumeration», «service», «repository»
- dinâmica:     «step», «decision», «outcome», «failure»
- estados:      «state», «final state», «failure»
"""
from __future__ import annotations

import re

NODE_RE = re.compile(
    r'\b([A-Za-z_][A-Za-z0-9_]*)\s*(\(\[|\[\(|\[|\()\s*"([^"]*)"\s*(\)\]|\]\)|\]|\))'
)

CLASS_LINE_RE = re.compile(r"^\s*class\s+([A-Za-z0-9_,\s]+?)\s+(\w+)\s*$")
STYLE_LINE_RE = re.compile(r"^(\s*style\s+)([A-Za-z0-9_]+)(.*)$")

STEREOTYPES = {
    "person": "person",
    "system": "system",
    "container": "container",
    "component": "component",
    "queue": "queue",
    "external": "external system",
    "actor": "person",
    "step": "step",
    "decision": "decision",
    "ok": "outcome",
    "bad": "failure",
    "host": "deployment node",
    "note": "note",
    "aggregate": "aggregate",
    "entity": "entity",
    "value": "value object",
    "enum": "enumeration",
    "service": "service",
    "repo": "repository",
    "state": "state",
    "final": "final state",
}

BOUNDARY_STYLE = "fill:#FFFFFF,fill-opacity:0.35,stroke:#9AA8B8,stroke-width:1.5px,color:#344563"


def class_map(lines: list[str]) -> dict[str, str]:
    classes: dict[str, str] = {}
    for line in lines:
        match = CLASS_LINE_RE.match(line)
        if not match:
            continue
        ids, class_name = match.group(1), match.group(2)
        for node_id in ids.split(","):
            node_id = node_id.strip()
            if node_id:
                classes[node_id] = class_name
    return classes


def stereotype_for(class_name: str, open_shape: str) -> str:
    if class_name == "store":
        return "database" if open_shape == "[(" else "entity"
    return STEREOTYPES.get(class_name, "component")


def transform_c4(body: str) -> str:
    lines = body.splitlines()
    classes = class_map(lines)
    out: list[str] = []

    for line in lines:
        stripped = line.strip()

        # Estilos de subgrafos: troca o amarelo padrão por uma boundary C4.
        if stripped.startswith("style "):
            match = STYLE_LINE_RE.match(line)
            if match:
                line = f"{match.group(1)}{match.group(2)} {BOUNDARY_STYLE}"
            out.append(line)
            continue

        # Não mexe em subgrafos, definições de classe, diretivas e layout.
        if stripped.startswith(("subgraph ", "classDef ", "class ", "%%", "flowchart ", "direction ", "linkStyle ")):
            out.append(line)
            continue

        def replace(match: re.Match[str]) -> str:
            node_id, open_shape, label, close_shape = match.groups()
            if label.startswith("«"):
                return match.group(0)
            class_name = classes.get(node_id, "state" if open_shape == "([" else "store" if open_shape == "[(" else "component")
            stereotype = stereotype_for(class_name, open_shape)
            new_label = f"«{stereotype}»<br/>{label}"
            return f'{node_id}{open_shape}"{new_label}"{close_shape}'

        out.append(NODE_RE.sub(replace, line))

    return "\n".join(out)


if __name__ == "__main__":
    import sys
    from pathlib import Path

    for path in map(Path, sys.argv[1:]):
        path.write_text(transform_c4(path.read_text(encoding="utf-8")) + "\n", encoding="utf-8")
        print("estilizado", path)
