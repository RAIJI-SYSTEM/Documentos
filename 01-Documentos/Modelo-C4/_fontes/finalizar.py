#!/usr/bin/env python3
"""Converte todas as fontes .mmd em .drawio e organiza nas pastas de nível."""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MERMAID = ROOT / "_fontes" / "mermaid"

FOLDERS = {
    "C4-Nivel-1": "01-contexto",
    "C4-Nivel-2": "02-containers",
    "C4-Nivel-3": "03-componentes",
    "C4-Nivel-4": "04-codigo",
    "C4-Dinamica": "05-dinamicas",
    "C4-Implantacao": "06-implantacao",
}

# Direção do layout ELK por família de diagrama
DIRECTIONS = {
    "C4-Nivel-1-Contexto-Sistema": "RIGHT",
    "C4-Nivel-3-Componentes-Kong-Gateway": "RIGHT",
    "C4-Nivel-4-Codigo-Estados-Carona-Pagamento": "RIGHT",
    "C4-Nivel-4-Codigo-Estados-Encomenda-Mural-Frete": "RIGHT",
    "C4-Nivel-4-Codigo-Estados-Usuario-CNH-Empresa": "RIGHT",
}

TITLES = {
    "C4-Nivel-1-Contexto-Sistema": "C4 Nível 1 — Contexto do Sistema",
    "C4-Nivel-2-Containers-Aplicacao": "C4 Nível 2 — Containers de Aplicação",
    "C4-Nivel-2-Containers-Dados-Eventos": "C4 Nível 2 — Containers de Dados e Eventos",
    "C4-Nivel-3-Componentes-Front-PWA-BFF": "C4 Nível 3 — Componentes do FRONT-PWA e BFF",
    "C4-Nivel-3-Componentes-Kong-Gateway": "C4 Nível 3 — Componentes do Kong Gateway",
    "C4-Nivel-3-Componentes-Monolito-Modulos": "C4 Nível 3 — Módulos do Monólito",
    "C4-Nivel-3-Componentes-Monolito-Caronas": "C4 Nível 3 — Componentes de Caronas",
    "C4-Nivel-3-Componentes-Monolito-Usuarios-Empresas-CNH": "C4 Nível 3 — Usuários, Empresas e CNH",
    "C4-Nivel-3-Componentes-Monolito-Entregas-Mural-Frete": "C4 Nível 3 — Entregas, Mural e Frete",
    "C4-Nivel-3-Componentes-Monolito-Pagamentos-Estornos": "C4 Nível 3 — Pagamentos e Estornos",
    "C4-Nivel-3-Componentes-Monolito-Repasses-Recompensas": "C4 Nível 3 — Repasses e Recompensas",
    "C4-Nivel-3-Componentes-Monolito-Notificacoes-Push": "C4 Nível 3 — Notificações e Push",
    "C4-Nivel-3-Componentes-Chat": "C4 Nível 3 — Componentes do Chat",
    "C4-Nivel-3-Componentes-Keycloak-Listener": "C4 Nível 3 — Keycloak e Listener",
    "C4-Nivel-4-Codigo-Dominio-Carona": "C4 Nível 4 — Domínio de Carona",
    "C4-Nivel-4-Codigo-Dominio-Encomenda-Frete-Mural": "C4 Nível 4 — Domínio de Encomenda, Frete e Mural",
    "C4-Nivel-4-Codigo-Dominio-Usuario-Empresa-CNH": "C4 Nível 4 — Domínio de Usuário, Empresa e CNH",
    "C4-Nivel-4-Codigo-Dominio-Chat": "C4 Nível 4 — Domínio de Chat",
    "C4-Nivel-4-Codigo-Dominio-Pagamento-Repasse": "C4 Nível 4 — Domínio de Pagamento e Repasse",
    "C4-Nivel-4-Codigo-Banco-Relacoes-Caronas-Dinheiro": "C4 Nível 4 — Banco: Caronas e Dinheiro",
    "C4-Nivel-4-Codigo-Banco-Relacoes-Entregas-Usuarios": "C4 Nível 4 — Banco: Entregas e Usuários",
    "C4-Nivel-4-Codigo-Estados-Carona-Pagamento": "C4 Nível 4 — Estados de Carona e Pagamento",
    "C4-Nivel-4-Codigo-Estados-Encomenda-Mural-Frete": "C4 Nível 4 — Estados de Encomenda, Mural e Frete",
    "C4-Nivel-4-Codigo-Estados-Usuario-CNH-Empresa": "C4 Nível 4 — Estados de Usuário, CNH e Empresa",
    "C4-Dinamica-01-Login-OIDC-PKCE": "C4 Dinâmica 01 — Login OIDC + PKCE",
    "C4-Dinamica-02-Busca-Reserva-Aceite-Pagamento": "C4 Dinâmica 02 — Busca, Reserva, Aceite e Pagamento",
    "C4-Dinamica-03-Ciclo-Carona-Grupo-Chat-Push": "C4 Dinâmica 03 — Ciclo da Carona, Grupo e Push",
    "C4-Dinamica-04-Encomenda-em-Carona": "C4 Dinâmica 04 — Encomenda em Carona",
    "C4-Dinamica-05-Mural-da-Regiao": "C4 Dinâmica 05 — Mural da Região",
    "C4-Dinamica-06-Frete-Empresa": "C4 Dinâmica 06 — Frete de Empresa",
    "C4-Dinamica-07-Chat-Anexos-S3-Push": "C4 Dinâmica 07 — Chat, Anexos no S3 e Push",
    "C4-Dinamica-08-CNH-Empresa-Roles": "C4 Dinâmica 08 — CNH, Empresa e Roles",
    "C4-Dinamica-09-Estorno-Repasse": "C4 Dinâmica 09 — Estorno e Repasse",
    "C4-Dinamica-10-Exclusao-Usuario": "C4 Dinâmica 10 — Exclusão de Usuário",
    "C4-Implantacao-01-Local-Docker": "C4 Implantação 01 — Ambiente Local Docker",
    "C4-Implantacao-02-AWS-EC2-ECR": "C4 Implantação 02 — AWS EC2 e ECR",
    "C4-Implantacao-03-CICD-Guardian": "C4 Implantação 03 — CI/CD e Guardian",
    "C4-Implantacao-04-Observabilidade": "C4 Implantação 04 — Observabilidade",
}


def folder_for(stem: str) -> str:
    for prefix, folder in FOLDERS.items():
        if stem.startswith(prefix):
            return folder
    raise SystemExit(f"sem pasta para {stem}")


def main() -> None:
    mmds = sorted(MERMAID.glob("*.mmd"))
    if len(mmds) != len(TITLES):
        print(f"aviso: {len(mmds)} fontes e {len(TITLES)} títulos")
    for mmd in mmds:
        stem = mmd.stem
        direction = DIRECTIONS.get(stem, "DOWN")
        layout = f'[{{"layout":"elkLayered","config":{{"elk.direction":"{direction}"}}}}]'
        tmp = MERMAID / f"{stem}.drawio"
        print(f"convertendo {stem} ({direction})")
        subprocess.run(
            [
                "docker", "run", "--rm",
                "-v", f"{MERMAID}:/data",
                "rlespinasse/drawio-desktop-headless:latest",
                "-x", "-f", "xml",
                "--layout", layout,
                "-o", f"/data/{stem}.drawio",
                f"/data/{stem}.mmd",
            ],
            check=True,
        )
        xml = tmp.read_text(encoding="utf-8")
        xml = re.sub(r'host="[^"]*"', 'host="app.diagrams.net" agent="raiji-c4"', xml, count=1)
        title = TITLES.get(stem, stem)
        xml = re.sub(r'name="pageWithNumber"', f'name="{title}"', xml, count=1)
        target = ROOT / folder_for(stem) / f"{stem}.drawio"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(xml, encoding="utf-8")
        tmp.unlink()

    print("concluído")


if __name__ == "__main__":
    main()
