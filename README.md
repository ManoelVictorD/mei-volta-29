# MEI Volta 29

Conferência guiada para MEI desenquadrado pedir volta ao Simei até 29/01/2027, com faixa de receita de 2026, calendário do DAS e checklist sem pedir senha.

**Vitrine:** https://manoelvictord.github.io/mei-volta-29/
**Tipo:** Web/PWA · **Licença:** MIT · **Custo:** zero

## A dor

MEI desenquadrado com receita de até R$ 110 mil em 2026 pode pedir volta ao Simei só até 29/01/2027, e o DAS de dezembro vence em 20/01/2027.

## Fonte e recorte

Ministério do Empreendedorismo, notícia de 17/12/2026 no gov.br; Lei Complementar nº 238/2026, conforme análise de mercado de 26/12/2026. Dados conferidos em 31/12/2026, com validade de revisão até
2027-01-29; vencida a validade, o gate de frescor falha alto e pede
revisão da fonte. O que a fonte não publica aparece como não publicado ou
nulo, nunca como zero inventado.

## Como usar

Abra a vitrine e use a ferramenta no navegador: nenhum dado sai da máquina,
nenhuma senha é pedida. O núcleo de regra em Python fica em `src/`, com a
mesma regra da interface, e roda com `python -m unittest discover -s tests`.

## Verificação

Testes unitários e de contrato, cobertura com limiar, mutação dirigida, fuzz
determinístico, lint, tipos, orçamento de performance, QA visual em três
larguras com console silencioso, axe-core e regressão visual com baseline,
links íntegros com injeção de falha de rede, Socket Firewall, ZAP semanal,
uptime horário, CodeQL, Semgrep, Gitleaks, TruffleHog, SBOM e Scorecard no
CI. Matriz de camadas em `docs/TESTES.md`, vereditos em
`docs/AUDITORIA-ESPECIALIZADA.md` e `docs/ESPECIALISTAS.md`.

## Segurança

Modelo de ameaças em `THREAT-MODEL.md`, relato privado de vulnerabilidade
habilitado e dependências vigiadas pelo Dependabot. Cybersecurity aqui é
prática verificável, não selo decorativo.

<!-- tripwire de detecção: https://canarytokens.com/terms/stuff/gshjn6kzvcakb7nfylu4aldiw/contact.php -->
