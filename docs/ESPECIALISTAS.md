# Especialistas e arsenal aplicado: mei-volta-29

Arsenal é para aplicar. Cada referência abaixo sustentou uma decisão
deste produto, com a evidência nomeada no repositório. Referências
de 31/12/2026 vêm da fila A108 da varredura do arsenal.

| Referência estudada | Decisão que ela sustentou | Evidência no produto |
|---|---|---|
| GoogleChrome/workbox | PWA offline com service worker e cache da vitrine | sw.js e manifest.webmanifest |
| microsoft/playwright | QA visual real em três larguras com console silencioso | scripts/qa_visual.py e scripts/console_check.py |
| heroui-inc/heroui-native (A108) | Acessibilidade e performance como critério de interface | rótulos conferidos no QA visual; orçamento em scripts/perf_budget.py |

N/A nomeado: referência de 3D imersivo da varredura A108 não se aplica
a este tipo sem superfície 3D; identidade e acessibilidade dela entram
pelos critérios A92/A100/A101 já aplicados na vitrine.

## Vereditos por departamento (ESP-01 a ESP-21)

Conferidos na correcao da auditoria de 2026-12-31, referencia para
decisao para evidencia em cada linha.

| ID | Departamento | Veredito | Evidencia |
|---|---|---|---|
| ESP-01 | Produto e requisitos | PASSA | Dor com prazo 29/01/2027 e fonte oficial declarada, checklist sem pedir senha |
| ESP-02 | Arquitetura de software | PASSA | Nucleo Python puro em src/ e vitrine estatica espelhando a mesma regra |
| ESP-03 | UX e design system | PASSA | Tokens em assets/style.css, estados vazio/carregando/pronto/erro, calendario de janeiro |
| ESP-04 | Front-end | PASSA | Sem innerHTML, console silencioso, axe 0 critical/serious nos 3 viewports |
| ESP-05 | Back-end e API | PASSA | Nucleo Python local com validacao e coverage; sem servidor exposto |
| ESP-06 | Dados e BI | PASSA | Faixas 81 mil, 97,2 mil e 110 mil com fonte, data e validade de revisao |
| ESP-07 | Mobile | PASSA | PWA com service worker, responsivo 390px sem overflow |
| ESP-08 | Desktop | N/A | Sem aplicativo desktop empacotado: superficie inexistente |
| ESP-09 | IoT e embarcado | N/A | Sem firmware ou hardware: superficie inexistente |
| ESP-10 | Cloud, DevOps e SRE | PASSA | Pages com security.txt, uptime horario, ZAP semanal, custo zero |
| ESP-11 | Seguranca ofensiva | PASSA | Fuzz de 3000 entradas, ZAP baseline fail_action true, entrada hostil vira erro |
| ESP-12 | Seguranca defensiva e AppSec | PASSA | Actions pinadas com actions.lock, canario A49 https, CODEOWNERS A70, CodeQL e Semgrep |
| ESP-13 | Privacidade, LGPD e governanca de IA | PASSA | Calculo so no navegador, zero coleta, nunca pede senha do Gov.br |
| ESP-14 | QA e testes | PASSA | Matriz em docs/TESTES.md: unidade, contrato, mutacao, fuzz, axe, regressao visual |
| ESP-15 | Performance | PASSA | Orcamento de nucleo e vitrine medido em scripts/perf_budget.py |
| ESP-16 | Acessibilidade | PASSA | Axe real, contraste AA corrigido e medido, forced-colors, foco visivel |
| ESP-17 | Codigo limpo e higiene | PASSA | Ruff, mypy, pre-commit gitleaks, sem monolito |
| ESP-18 | Documentacao e DX | PASSA | README, METODOLOGIA, TESTES, auditoria especializada, runbook e incidente |
| ESP-19 | Release e supply chain | PASSA | SBOM CycloneDX, pip-audit, Socket Firewall, Dependabot com cooldown |
| ESP-20 | Observabilidade e incidente | PASSA | Uptime com issue, canario A49, docs/RUNBOOK.md e INCIDENT-RESPONSE.md |
| ESP-21 | Dados, ML e IA | N/A | Sem modelo ou ML proprio: superficie inexistente; regra fiscal deterministica |
