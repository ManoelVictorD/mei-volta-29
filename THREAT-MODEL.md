# Modelo de ameaças: MEI Volta 29

## Superfícies

Vitrine estática no GitHub Pages, núcleo Python local e arquivos de dados do
recorte. Sem servidor próprio, sem conta, sem coleta de dado pessoal.

| Ameaça | Controle | Teste |
|---|---|---|
| Entrada maliciosa quebra a regra | Validação de tipo e faixa no núcleo, erro declarado | Testes unitários e fuzz de 3000 entradas |
| Dado externo injeta marcação na interface | Sem innerHTML; texto sempre por textContent | Gate de contrato e QA visual |
| Fonte vence e o número apodrece | Validade 2027-01-29 com gate que falha ao vencer | Workflow de frescor |
| Segredo vaza no repositório | Gitleaks, TruffleHog, secret scanning e push protection | Workflows de secret scan |
| Dependência vulnerável | Dependabot, pip-audit, dependency review e SBOM | CI de dependências |
| Cópia silenciosa do repositório | Canário de detecção plantado e conferido sem acesso | Workflow canary-trava |
| Console poluído esconde erro real | Console silencioso como gate | console-check e QA visual |

## N/A justificados

Autenticação, sessão e banco de dados: superfície inexistente nesta entrega
local e estática. DAST ZAP roda semanal contra a vitrine ao vivo com fail_action true. HIL físico: só onde o tipo pede,
com roteiro e ressalva no repositório.

Tripwire de detecção (nunca acessar): https://canarytokens.com/terms/stuff/gshjn6kzvcakb7nfylu4aldiw/contact.php

## Cobertura por catalogo (A57-A64)

- A57 catalogo de ameacas: vitrine estatica e nucleo Python local,
  sem servidor proprio, conta ou banco. Linhas aplicaveis na tabela
  acima; autenticacao e sessao sao N/A por superficie inexistente.
- A58 entrada hostil: receita e meses validados no nucleo Python e
  na tela; valor fora da faixa vira estado erro com recuperacao.
- A59 injecao e XSS: sem innerHTML, texto sempre por textContent,
  gate de contrato reprova marcacao montada com dado externo.
- A60 segredo e credencial: gitleaks, TruffleHog verificado, secret
  scanning e push protection; a ferramenta nunca pede senha Gov.br.
- A61 dependencia e supply chain: zero dependencia de runtime;
  dev pinado em requirements-dev.txt, pip-audit, Socket Firewall,
  SBOM CycloneDX, Dependabot com cooldown e actions.lock.
- A62 dado vencido: validade de revisao 2027-01-29 com gate de
  frescor que falha alto ao vencer, fonte e data declaradas.
- A63 privacidade e LGPD: calculo so no navegador, sem coleta, sem
  envio de receita ou documento para servidor algum.
- A64 copia e abuso: canario A49 em https plantado e conferido sem
  acesso, CODEOWNERS A70, ZAP semanal e uptime horario com alerta.
