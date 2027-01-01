"""Falha se o relatorio JSON do ZAP baseline tiver alerta HIGH."""
import json
import pathlib
import sys


def main() -> int:
    caminho = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "report_json.json")
    relatorio = json.loads(caminho.read_text(encoding="utf-8"))
    altos = []
    for site in relatorio.get("site", []):
        for alerta in site.get("alerts", []):
            if str(alerta.get("riskcode")) == "3" or "high" in str(alerta.get("riskdesc", "")).lower():
                altos.append(f"{alerta.get('name')} ({alerta.get('riskdesc')})")
    if altos:
        print(f"ZAP REPROVADO: {len(altos)} alerta(s) HIGH: {'; '.join(altos)}")
        return 1
    print("ZAP OK: nenhum alerta HIGH no relatorio baseline.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
